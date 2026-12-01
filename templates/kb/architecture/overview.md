---
id: architecture-overview
type: concept
summary: The components of the system, what each hides, the state it owns and what it depends on.
domain: architecture
last-updated: YYYY-MM-DD
related: [architecture-drivers, critical-core]
---

# Architecture overview

## One-liner
[The system's shape in one sentence.]

## Components

Checked by `tools/arch-check.py`: paths are backticked, dependencies name other components or `-`.

| Component | Paths | Depends on | Hides | Owns state | Authority |
|---|---|---|---|---|---|
| [name] | `[src/dir]` | [other components, or -] | [the decision likely to change] | [state, or -] | [capabilities] |

## Dependency rules
[Direction of dependencies, layers, what must never depend on what.]
For each material rule, name the compiler/module restriction or CI check that
enforces it, plus a deliberate violation it rejects. If only review is possible,
name its owner and limits. `arch-check.py` observes Git history, not actual imports.

## Interaction contracts, when relevant
For each interaction affected by concurrency, distribution or partial failure:
- Participants, protocol/version, control and initialization ownership: [details]
- Ordering, concurrency, queue bounds and overload behavior: [details]
- Transaction boundary and evidence of the final effect: [details]
- Timeout, cancellation, replay key/conflict policy and retention: [details]
- Incompatible assumptions, bounded probe and resolution: [evidence or blocker]
- Contract/fault-injection tests and known limits: [commands and evidence]

## Execution and deployment views, when needed
[Processes/tasks and synchronization; nodes and failure domains; a representative
scenario through them. Label arrow meanings. Omit views that add no information
to the code map; link detailed protocol documents rather than copying them here.]
