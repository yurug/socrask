#!/usr/bin/env python3
"""Run the engineering guidance's examples, including deliberately broken cases.

These tests establish the local examples' behavior, not methodology adoption in
arbitrary projects. Negative controls must fail the same contract or clean-room
execution that accepts the correct fixture. No network account or dependency
installation is required; the suite is discovered by tools/ci-local.sh.
"""

import importlib.util
import os
from pathlib import Path
import shutil
import sqlite3
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import Mock
import zipfile


EXAMPLE = Path(__file__).resolve().parents[1] / "skills/spec-driven-dev/fixtures/engineering-contracts"
spec = importlib.util.spec_from_file_location("receipts", EXAMPLE / "receipts.py")
receipts = importlib.util.module_from_spec(spec)
spec.loader.exec_module(receipts)


class MemoryReceipts:
    """Fast substitute for the receipt contract; no durability or locking claim."""

    def __init__(self):
        self.values = {}

    def put(self, operation, value):
        if not isinstance(operation, str) or not operation or not isinstance(value, str):
            raise ValueError("invalid input")
        if operation in self.values and self.values[operation] != value:
            raise ValueError("conflicting replay")
        self.values[operation] = value
        return value

    def get(self, operation):
        return self.values.get(operation)


class ReceiptContracts(unittest.TestCase):
    def assert_receipt_contract(self, store):
        """Check observable outcomes, including a valid empty string, on fresh stores."""
        self.assertIsNone(store.get("missing"))
        self.assertEqual(store.put("operation", ""), "")
        self.assertEqual(store.put("operation", ""), "")
        with self.assertRaises(ValueError):
            store.put("operation", "replacement")
        self.assertEqual(store.get("operation"), "")
        for operation, value in [("", "x"), (None, "x"), ("other", None)]:
            with self.assertRaises(ValueError):
                store.put(operation, value)

    def test_P5_real_and_fake_satisfy_the_same_contract(self):
        self.assert_receipt_contract(MemoryReceipts())
        with receipts.ReceiptStore(":memory:") as store:
            self.assert_receipt_contract(store)

    def test_P5_contract_detects_a_changed_provider(self):
        class OverwritingProvider(MemoryReceipts):
            def put(self, operation, value):
                self.values[operation] = value
                return value

        # Simulate an upgrade that silently changes conflict semantics. The
        # retained contract must fail, rather than accepting the new behavior.
        with self.assertRaises(AssertionError):
            self.assert_receipt_contract(OverwritingProvider())

    def assert_lost_ack_replay(self, deliver):
        """Observe the committed effect before notification and before any retry."""
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "receipts.sqlite"

            def lose_acknowledgement(value):
                # A separate connection sees only committed state. Checking here
                # catches notification-before-commit, which a later retry masks.
                with receipts.ReceiptStore(path) as observer:
                    self.assertEqual(observer.get("request-1"), value)
                raise TimeoutError("acknowledgement lost")

            failed_channel = Mock(side_effect=lose_acknowledgement)
            with receipts.ReceiptStore(path) as store:
                with self.assertRaises(TimeoutError):
                    deliver(store, "request-1", "payload", failed_channel)
            with receipts.ReceiptStore(path) as store:
                self.assertEqual(store.get("request-1"), "payload")
                self.assertEqual(store.connection.execute("SELECT count(*) FROM receipts").fetchone()[0], 1)
                channel = Mock()
                deliver(store, "request-1", "payload", channel)
                channel.assert_called_once_with("payload")
                self.assertEqual(store.get("request-1"), "payload")
                # Count the durable effect independently of deliver's return.
                self.assertEqual(store.connection.execute("SELECT count(*) FROM receipts").fetchone()[0], 1)
                with self.assertRaises(ValueError):
                    store.put("request-1", "different")

    def test_P6_lost_acknowledgement_replays_after_reopening(self):
        self.assert_lost_ack_replay(receipts.deliver)

    def test_P6_notification_before_commit_fails_the_same_contract(self):
        def premature_acknowledgement(store, operation, value, acknowledge):
            acknowledge(value)
            return store.put(operation, value)

        with self.assertRaises(AssertionError):
            self.assert_lost_ack_replay(premature_acknowledgement)

    def test_P6_precommit_interruption_rolls_back(self):
        class InterruptedConnection:
            def __init__(self, connection):
                self.connection = connection

            def __enter__(self):
                self.connection.__enter__()
                return self

            def __exit__(self, *args):
                return self.connection.__exit__(*args)

            def execute(self, sql, *args):
                if sql.startswith("SELECT"):
                    raise KeyboardInterrupt("cancelled after insertion, before commit")
                return self.connection.execute(sql, *args)

        with receipts.ReceiptStore(":memory:") as store:
            connection = store.connection
            store.connection = InterruptedConnection(connection)
            try:
                with self.assertRaises(KeyboardInterrupt):
                    store.put("cancelled", "value")
            finally:
                store.connection = connection
            self.assertIsNone(store.get("cancelled"))
            self.assertEqual(store.put("cancelled", "retry"), "retry")

    def test_P5_database_errors_are_not_successful_absence(self):
        store = receipts.ReceiptStore(":memory:")
        store.close()
        with self.assertRaises(sqlite3.ProgrammingError):
            store.get("missing")


class CleanBuildContracts(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)

    def build(self, name, *, domain=None, adapter=None, missing=False):
        """Give each build only declared sources, its builder and a fresh HOME."""
        root = self.root / name
        root.mkdir()
        (root / "domain.py").write_text(domain or "def normalize(value):\n    return value.strip().lower()\n")
        if not missing:
            (root / "adapter.py").write_text(adapter or
                "from domain import normalize\nprint(normalize(' READY '))\n")
        shutil.copyfile(EXAMPLE / "build.py", root / "build.py")
        (root / "home").mkdir()
        os.utime(root / "domain.py", (1 if name == "first" else 100000,)*2)
        # -I excludes user site packages and ambient Python search paths.
        environment = {"PATH": os.defpath, "HOME": str(root / "home"), "TZ": "UTC"}
        result = subprocess.run([sys.executable, "-I", "build.py", ".", "artifact.zip"],
            cwd=root, env=environment, capture_output=True, text=True)
        return root, result

    def run_artifact(self, root):
        extracted = root / "extracted"
        with zipfile.ZipFile(root / "artifact.zip") as archive:
            archive.extractall(extracted)
        # Insert only the extracted artifact; isolated mode excludes the source
        # tree and user packages, exposing undeclared application imports.
        return subprocess.run([sys.executable, "-I", "-c",
            "import sys; sys.path.insert(0, sys.argv[1]); import adapter", str(extracted)],
            cwd=extracted, env={"PATH": os.defpath, "HOME": str(root / "home")},
            capture_output=True, text=True)

    def test_P9_clean_builds_are_byte_identical_and_run(self):
        first, result = self.build("first")
        self.assertEqual(result.returncode, 0, result.stderr)
        second, result = self.build("second")
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual((first / "artifact.zip").read_bytes(), (second / "artifact.zip").read_bytes())
        for root in (first, second):
            result = self.run_artifact(root)
            self.assertEqual(result.returncode, 0, result.stderr)
            self.assertEqual(result.stdout.strip(), "ready")

    def test_P9_forbidden_static_and_dynamic_dependencies_fail(self):
        for index, source in enumerate(("import adapter", "from adapter import normalize",
                                        "__import__('adapter')", "exec('import adapter')")):
            root, result = self.build(f"forbidden-{index}", domain=source)
            self.assertNotEqual(result.returncode, 0)
            self.assertIn("domain.py must not", result.stderr)
            self.assertFalse((root / "artifact.zip").exists())

    def test_P9_undeclared_local_dependency_fails_clean_execution(self):
        root, result = self.build("hidden", adapter="import local_settings\n")
        self.assertEqual(result.returncode, 0, result.stderr)
        # It can look fine on the author's machine while remaining absent from
        # the artifact. Building successfully is not functional reconstruction.
        (root / "local_settings.py").write_text("ENABLED = True\n")
        local = subprocess.run([sys.executable, "adapter.py"], cwd=root,
                               capture_output=True, text=True)
        self.assertEqual(local.returncode, 0, local.stderr)
        result = self.run_artifact(root)
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("No module named 'local_settings'", result.stderr)

    def test_P9_missing_declared_input_fails_before_artifact(self):
        root, result = self.build("missing", missing=True)
        self.assertNotEqual(result.returncode, 0)
        self.assertFalse((root / "artifact.zip").exists())


if __name__ == "__main__":
    unittest.main()
