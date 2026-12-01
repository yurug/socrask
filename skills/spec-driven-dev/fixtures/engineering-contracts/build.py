"""Build a two-module teaching package from declared source inputs only.

Run: python3 build.py SOURCE_DIRECTORY OUTPUT.zip
Inputs are domain.py and adapter.py, UTF-8 Python source. The artifact is an
uncompressed zip with fixed member order, timestamps and permissions. Python
and SQLite are runtime dependencies, not bundled into this archive. Record the
interpreter version when comparing builds; source identity is not runtime identity.

The dependency rule belongs to this example: domain.py is pure and has no
imports or dynamic code evaluation. adapter.py may depend on it. AST inspection
rejects ordinary violations, but aliases, native extensions and arbitrary
runtime loading need language-specific tools and review in a real project.
This is not a general import analyzer or a sandbox for untrusted Python.
"""

import ast
from pathlib import Path
import sys
import zipfile


INPUTS = ("domain.py", "adapter.py")


def check_domain(source):
    """Reject imports and direct dynamic evaluation in this pure domain module.

    Raise SyntaxError for invalid Python or ValueError for a dependency breach.
    The rule is intentionally stricter than an arbitrary application's layering.
    """
    tree = ast.parse(source)
    for node in ast.walk(tree):
        if isinstance(node, (ast.Import, ast.ImportFrom)):
            raise ValueError("domain.py must not import dependencies")
        if isinstance(node, ast.Call) and isinstance(node.func, ast.Name):
            if node.func.id in {"__import__", "eval", "exec"}:
                raise ValueError("domain.py must not load or evaluate code")


def build(source, output):
    """Write OUTPUT.zip from the two declared files in SOURCE.

    Validate all inputs before writing. Missing inputs, bad Python and dependency
    violations fail the build. Disk errors propagate; no atomic publication is
    claimed. Callers should build in scratch space before publishing an artifact.
    """
    source, output = Path(source), Path(output)
    inputs = [(name, (source / name).read_bytes()) for name in INPUTS]
    for name, content in inputs:
        compile(content, name, "exec")
    check_domain(dict(inputs)["domain.py"])
    with zipfile.ZipFile(output, "w", compression=zipfile.ZIP_STORED) as archive:
        for name, content in inputs:
            # ZIP's earliest timestamp avoids ambient clock and filesystem mtimes.
            member = zipfile.ZipInfo(name, date_time=(1980, 1, 1, 0, 0, 0))
            member.create_system = 3
            member.external_attr = 0o100644 << 16
            archive.writestr(member, content)


if __name__ == "__main__":
    if len(sys.argv) != 3:
        raise SystemExit("usage: build.py SOURCE_DIRECTORY OUTPUT.zip")
    build(*sys.argv[1:])
