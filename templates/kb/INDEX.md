---
id: index
type: index
summary: Master routing table for the KB -- reading order and quick-load bundles per goal.
domain: meta
last-updated: YYYY-MM-DD
related: [by-task, glossary]
---

# Project Knowledge Base -- Master Index

## What this KB covers
[2-sentence project summary. What it does and who it's for.]

## How to use this KB (for agents)

**Before anything else**, read:
- `GLOSSARY.md` -- canonical terms used throughout
- `architecture/overview.md` -- system shape
- `assumptions.md` -- choices not yet settled; an open row means ask before relying on it
- `risks.md` -- what could invalidate the plan, and the experiment that retired each risk
- `conventions/method.md` -- the project's own method rules (`M<n>`), stated by the engineer
- `conventions/tools.md` -- the project's tools; use one before you do rule-following work by hand

**Then navigate by task** -- see `indexes/by-task.md`

## Quick-load bundles

| Goal                          | Load these files (in order)                                      |
|-------------------------------|------------------------------------------------------------------|
| Implement a new module        | `indexes/by-task.md#implement`, `conventions/code-style.md`, `architecture/overview.md` |
| Implement an API integration  | `indexes/by-task.md#implement`, `external/INDEX.md`, relevant `external/<sdk>.md` |
| Change an interface or architecture | `indexes/by-task.md#implement`, `architecture/overview.md`, `architecture/drivers.md`, relevant ADR |
| Change a build or package     | `conventions/build.md`, `conventions/tools.md`, `conventions/testing-strategy.md` |
| Security audit                | `runbooks/audit-checklist.md`, `conventions/error-handling.md`, `architecture/overview.md` |
| Debug an issue                | `indexes/by-task.md#debug`, relevant `domain/` file              |
| Write or fix tests            | `indexes/by-task.md#test`, `conventions/testing-strategy.md`, `properties/INDEX.md` |
| Understand a domain concept   | `GLOSSARY.md`, relevant `domain/` file                           |

## File count & last updated
[N] files -- Last updated: [YYYY-MM-DD]
