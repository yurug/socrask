"""A durable receipt contract for the interaction and testing worked example.

An operation key identifies one effect: retaining its text in SQLite. Repeating
the same key and text returns that text; reusing the key with different text is
an error. The key and effect live in the same row and transaction, so a lost
acknowledgement can be recovered by replay after reopening the database.

This is a local, single-writer example. It does not deduplicate an external
payment, guarantee storage against hardware failure, or implement retention.
Deleting receipts would end the replay guarantee. The caller owns the store's
lifetime and supplies the acknowledgement channel; notification is outside the
transaction and does not decide whether the effect committed.
"""

import sqlite3


class ReceiptStore:
    """Own a SQLite connection until close; callers must use a context manager."""

    def __init__(self, path):
        """Open a database at path; propagate access and initialization errors."""
        self.connection = sqlite3.connect(path)
        try:
            self.connection.execute(
                "CREATE TABLE IF NOT EXISTS receipts "
                "(operation TEXT PRIMARY KEY, value TEXT NOT NULL)"
            )
            self.connection.commit()
        except BaseException:
            self.connection.close()
            raise

    def put(self, operation, value):
        """Retain text once per nonempty key; reject changed content on replay.

        Return the retained value after commit. ValueError means invalid input
        or a conflicting replay. Database failures propagate, leaving the caller
        responsible for reconciling an uncertain outcome with the same key.
        """
        if not isinstance(operation, str) or not operation:
            raise ValueError("operation must be nonempty text")
        if not isinstance(value, str):
            raise ValueError("value must be text")
        # A single transaction covers both insertion and the replay comparison.
        # On any exception, including cancellation, sqlite rolls it back.
        with self.connection:
            self.connection.execute(
                "INSERT INTO receipts VALUES (?, ?) ON CONFLICT(operation) DO NOTHING",
                (operation, value),
            )
            retained = self.connection.execute(
                "SELECT value FROM receipts WHERE operation = ?", (operation,)
            ).fetchone()[0]
            if retained != value:
                raise ValueError("operation already has different content")
        return retained

    def get(self, operation):
        """Return the retained text or None if absent; database failures propagate."""
        row = self.connection.execute(
            "SELECT value FROM receipts WHERE operation = ?", (operation,)
        ).fetchone()
        return row[0] if row else None

    def close(self):
        """Release the connection; uncommitted work is not retained."""
        self.connection.close()

    def __enter__(self):
        return self

    def __exit__(self, *_):
        self.close()


def deliver(store, operation, value, acknowledge):
    """Commit the local receipt before calling acknowledge(retained_value).

    A notification exception propagates after commit; retry with the SAME key
    and content. This guarantees one local receipt, not one notification.
    """
    retained = store.put(operation, value)
    acknowledge(retained)
    return retained
