---
id: architecture-review-YYYY-MM-DD
type: decision
summary: Architecture review of YYYY-MM-DD; outcome keep or restructure, judged against the drivers.
domain: architecture
last-updated: YYYY-MM-DD
---

# Architecture review, YYYY-MM-DD

Covers: [the HEAD commit judged]
Outcome: [keep | restructure]
ADR: [kb/architecture/decisions/ADR-N-....md, when restructuring]
Engineer: forebrief:[card-id]

## Trigger
[Milestone, Full-tier change, or the arch-check signal.]

## Drivers
[For each driver: still a requirement? still served? by what?]
[For a consequential choice: concrete alternatives, quality scenarios and evidence;
state whether each claim was measured, estimated or remains untested.]

## Changed boundaries
[Interaction assumptions, relevant execution/deployment views, commit and failure
semantics, and their tests. For changed interfaces: consumer visibility, remaining
migrations and removal evidence. For structural/build changes: actual dependency
check results and clean reconstruction evidence, with limits. Omit unaffected items.]

## Signals
[Each arch-check signal and its explanation.]

## Formal assurance
[Each kernel that `core-check.py --report` names as a candidate: stay at A0, or
promote to A1 or A2, with the roadmap task. Omit when no kernel is declared.]
