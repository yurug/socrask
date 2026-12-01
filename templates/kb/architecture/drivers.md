---
id: architecture-drivers
type: constraint
summary: The product requirements and quality attributes that shape the structure, and the choice that serves each.
domain: architecture
last-updated: YYYY-MM-DD
related: [architecture-overview]
---

# Architectural drivers

## One-liner
Why the structure is what it is: each driver names the choice that serves it.

## Drivers

Checked by `tools/arch-check.py`. Revisit at each architecture review.

| Driver | Source | Served by |
|---|---|---|
| [e.g. p99 latency under 50 ms] | [NF2, roadmap M2, external source] | [the structural choice that serves it] |

## Quality scenarios for consequential choices

For each driver used to compare designs, record:
- Context/load and stimulus: [environment and event]
- Expected response and threshold: [measurable result]
- Alternatives and tradeoff: [ADR and the cost to another objective]
- Evidence: [test/benchmark command, environment and result; distinguish an
  estimate or untested hypothesis from a measurement]
- Re-evaluation trigger: [what observation would reopen the choice]

`arch-check.py` checks the driver table's shape, not these measurements or whether
the scenario represents the requirement. The architecture review judges those.
