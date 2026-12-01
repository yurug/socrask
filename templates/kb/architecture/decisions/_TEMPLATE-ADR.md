---
id: adr-NNN
type: decision
summary: <one sentence -- the decision taken and its main consequence>
status: proposed  # proposed | accepted | deprecated | superseded-by: adr-XXX
date: YYYY-MM-DD
---

# ADR-NNN: [Decision title]

## Context
[What problem we were solving, constraints we had]

## Decision
[What we chose and why]

## Alternatives and quality evidence
[For a consequential structural choice: two plausible interface sketches and
representative uses, the complexity each imposes on callers, and the driver
scenarios used to compare them. Link measured evidence or mark claims untested.
Local changes within a settled design may omit this section with that reason.]

## Consequences
**Positive:** ...
**Negative / watch out for:** ...

## Interface transition, when consumers upgrade independently
- Consumers, owners and visibility limits: [known and unobservable users]
- Coexistence and compatibility: [old/new states and their contract checks]
- Migration owner, batches and ledger tasks: [include lagging consumers]
- Removal condition and review date: [evidence; zero observed calls alone is
  insufficient with incomplete visibility; cite any accepted support-policy risk]
- Recovery and re-evaluation: [rollback/forward repair, data affected, exit cost
  and trigger; identify irreversible steps before running them]

## What this means for implementers
- [Concrete guidance for someone writing code based on this decision]

## What this does not cover
- [Adjacent decisions explicitly NOT made here (with pointer if made elsewhere)]
- [What breaks if an assumption in Context stops holding]
