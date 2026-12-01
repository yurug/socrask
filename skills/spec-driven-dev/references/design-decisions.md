# Compare consequential designs

Use this for a structural choice whose cost or uncertainty warrants comparison.
Forebrief already owns the human decision; the ADR retains the alternatives and
evidence. Local changes within a settled design do not need two designs.

## Make alternatives concrete

Sketch at least two plausible interfaces and a representative call sequence for
each. Compare what callers must know, hidden decisions, failure behavior and
cost of change. Technology names or an obviously unsuitable option do not count.
A paper sketch is enough unless the uncertain claim needs a measured experiment.
Reuse existing sketches when the design has already been compared.

For each relevant quality driver, record a scenario: context and load, stimulus,
expected response, measurable threshold and cost to another objective. Mark
measurements, estimates and untested hypotheses distinctly. Link the chosen
design, rejected tradeoffs and re-evaluation trigger in the ADR; present the
meaningful choice through Forebrief without reopening existing authorization.

## Worked choice: storing an acknowledged receipt

Requirement: after a lost reply, a caller can retry without duplicating the
stored receipt. Compare these two legitimate interfaces:

```python
# A: caller controls a transaction; useful for several related writes.
with store.transaction() as tx:
    if not tx.contains(key):
        tx.insert(key, value)
    retained = tx.read(key)
    if retained != value:
        raise ValueError("conflicting replay")
acknowledge(retained)

# B: store owns the single-receipt transaction and replay conflict check.
retained = store.put(key, value)
acknowledge(retained)
```

A permits multiple atomic writes, but every caller must understand transaction
lifetime and reject a repeated key with different content. B hides those details
and is chosen for this single-effect contract; it cannot compose several writes
into a larger transaction. That need would reopen the decision.

Scenario: on a local single-writer database, commit K/V, lose the reply, reopen,
then replay K/V. Expected response: V; threshold: exactly one retained row and
no conflicting overwrite. The [executable example](interaction-contracts.md)
checks this. If a product also requires a p99 latency target at a specified load,
benchmark it on a named environment. The local test provides no latency evidence.
The tradeoff is simpler callers against less caller control of atomic composition.

## Remove unnecessary error cases through the contract

Ask whether a case needs to be an error at all. An operation `ensure_absent(key)`
can succeed when the key is already absent if the desired outcome is absence.
An operation `delete_existing(key)` must still fail on absence when the caller
needs evidence that an object existed. Choose the meaning before implementation.
Both must report permission, storage and network failures rather than treating
an inability to check as absence. The same distinction applies to replaying a
receipt: identical content is normal; conflicting content remains an error.

## Review boundary

Review the sketches for plausible alternatives and the scenario for relevance.
Tests verify chosen observable contracts, not that the design is optimal. Driver
tables and ADR fields retain evidence; their presence alone proves neither a
measurement nor a useful comparison. Do not turn every small change into an ATAM
workshop or require every project to track every quality attribute.

Sources: [Ousterhout's design principles](https://web.stanford.edu/~ouster/cgi-bin/cs190-winter20/lecture.php?topic=bookReview),
[error handling](https://web.stanford.edu/~ouster/cgi-bin/cs190-spring15/lecture.php?topic=errorHandling),
[ATAM](https://www.sei.cmu.edu/library/atam-method-for-architecture-evaluation/).
