# Contracts between components

Read this before integrating components whose correctness depends on ordering,
concurrency, transactions, retries or remote effects. A dependency arrow alone
does not describe those obligations. Keep the contract beside the interaction
in `kb/architecture/overview.md`; link detailed protocols from there.

## Before implementation

Compare both sides' assumptions, using an experiment when documentation is not
enough. Record only the dimensions that affect this interaction:

- **Control:** who calls whom, who owns the event loop, whether callbacks may
  re-enter, and who starts and stops each participant.
- **Data:** format/version, ownership, ordering and transaction boundaries.
- **Failure:** what timeout or cancellation means before and after commit;
  whether retries reuse a stable operation key, and how long deduplication lasts.
- **Capacity:** concurrency limits, queue bounds and what happens under overload.
- **Guarantee:** the observable business effect, where it becomes durable, and
  the evidence that establishes it. An accepted message is not a completed effect.

If assumptions conflict, record the evidence before building dependent work.
Use [the blocker protocol](blockers.md): resolve within the existing mandate or
ask the human with feasible options and a recommendation. Do not re-ask a settled
decision. Continue independent tasks while the affected contract is unresolved.

For example, a host owns an asynchronous event loop, but an SDK starts and blocks
its own loop on each call. A bounded integration probe fails before any feature
is built. Options may be an asynchronous SDK adapter, a separate worker process,
or changing the integration scope. Show the latency, cancellation and operational
cost of each feasible option; test feasibility before recommending it.

## Views when the code map is insufficient

For concurrent or distributed work, add the relevant view to the same overview:
processes/tasks and synchronization; deployment nodes and failure domains; a
representative scenario through them. Label arrows as calls, messages, data or
source dependencies. A single-process library does not need five diagrams.

## Worked interaction: a receipt with a lost acknowledgement

The [receipt example](../fixtures/engineering-contracts/receipts.py) retains one
text value per operation key in SQLite. That row is the entire business effect.
The same transaction records both the key and value. Commit precedes notification.

1. The caller sends key K and value V. The store commits the row.
2. Notification fails. The caller knows the outcome is uncertain, not absent.
3. After reopening the database, the caller repeats K and V. The store returns V
   without creating a second row. K with a different value is rejected.
4. An interruption before commit rolls the insertion back. A retry can create it.

`python3 tools/test-engineering-contracts.py` tests both sides of that commit
boundary. A separate connection checks the effect inside notification and before
retry; the same contract rejects an implementation that notifies before commit.
The notification mock injects a channel failure; it does not prove a real
provider's timeout semantics. The scenario is local and single-writer. Reopening
a connection is not a power-loss test. Moving an email or payment outside this
transaction requires a separate effect protocol; the example cannot make it atomic.

## Review and enforcement

Link each material guarantee to a contract, integration or fault-injection test.
Use the real adapter when validating an external protocol, within authorized
access and effects. An unavailable environment leaves that evidence pending.
Review incompatible assumptions before dispatch and recheck after an upgrade.
The architecture history checker cannot verify protocol compatibility or prove
that these tests cover every failure. Human review judges that boundary.

Sources: [Garlan and Shaw](https://www.cs.cmu.edu/~able/paper_abstracts/intro_softarch.html),
[Architectural Mismatch](https://www.cs.cmu.edu/afs/cs/project/able/www/paper_abstracts/archmismatch-icse17.html),
[Kruchten's views](https://www.cs.ubc.ca/~gregor/teaching/papers/4%2B1view-architecture.pdf),
[end-to-end arguments](https://web.mit.edu/Saltzer/www/publications/endtoend/endtoend.pdf).
