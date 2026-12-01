# Evolve and retire interfaces

Read this when changing or removing an interface with independently upgraded
consumers: APIs, CLIs, events, library exports or persistent formats. A private
format migrated atomically with all its readers can use the existing version
and migration rule. Independent consumers need a staged plan.

Keep that plan in the decision's ADR and its tasks in the existing ledger.
The owner of the change owns migration progress; do not distribute an unfunded
instruction to consumers and assume migration will happen.

## Record before migration

- **Consumers and visibility:** known clients and owners, supported versions,
  guarantees, observed reliance on incidental behavior, and unobservable users.
  A dependency graph or telemetry sample cannot establish complete visibility.
- **Target and coexistence:** replacement contract, compatibility window,
  intermediate states that must work, and tests of old/new producers and readers.
- **Execution:** owner, notification/documentation, ordered batches, resumable
  transformation when useful, and evidence after each batch. Dry-run a codemod
  before applying it broadly. Track failed and remaining migrations.
- **Exit:** remaining consumers, a justified removal condition, review date and
  the evidence required to stop supporting the old interface.
- **Recovery:** rollback or forward repair, affected data, cost of replacement
  and the condition that reopens the decision. A lossy migration may preclude
  rollback; make that a decision before it runs.

Version the persisted format or protocol as required by component design.
Do not treat a version bump as proof of compatibility. Test actual consumer
behavior, including accidental dependencies that would make removal disruptive.
Resolve scope or support-policy decisions through the existing Forebrief mandate.

## Worked migration: rename a JSON field

An API replaces `name` with `display_name`; independently deployed clients still
read `name`. The accepted transition defines that both fields have the same value.

1. Add `display_name` while retaining `name`; test old and new readers against
   the transitional response. Check that strict readers tolerate the added field.
2. Notify known owners and migrate readers in bounded batches. Record each
   version's contract evidence; retain the old field while a known client lags.
3. Review the lagging client with its owner: finish the migration, extend the
   compatibility period, or make an explicit support decision with the engineer.
4. Remove `name` only when the recorded condition is met. With complete consumer
   inventory this may be verified migration of every supported client. With
   public or offline clients, it instead needs an agreed version/support policy,
   documented notice and explicit acceptance of residual breakage risk.

Zero observed calls is not the removal condition when observation is incomplete.
For rollback, the server can restore the alias while the old data remains;
deleting that data is a separate, potentially irreversible step. This example's
dual-field approach is unsuitable if readers reject unknown fields: choose a
versioned endpoint or negotiate another compatible transition before rollout.

## Evidence and limits

Re-run retained dependency and consumer contracts on upgrades. Keep migration
progress, failures and consumer exceptions in the ledger; acceptance is separate
from code completion. Reviews check the removal argument and authority to accept
remaining risk. No generic script can infer all consumers from silence in logs.
This guidance plans change; it does not supply a production rollout system or
demonstrate that a project's rollback works.

Sources: [Deprecation](https://abseil.io/resources/swe-book/html/ch15.html) and
[Large-Scale Changes](https://abseil.io/resources/swe-book/html/ch22.html).
