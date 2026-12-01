# Changelog

## 0.31.0 — 2026-12-01

Engineering guidance covers dependency contracts, interface changes and build evidence.

- Tests select real dependencies or justified doubles. Retained contracts run on
  upgrades; coverage guides review instead of imposing a test count.
- Interaction contracts expose incompatible assumptions before integration and
  distinguish message delivery, commit and the final effect.
- Interface transitions record consumers, migration ownership, compatibility and
  removal evidence, including lagging clients and incomplete visibility.
- Structural choices compare concrete interfaces against measurable quality
  scenarios. The ADR retains tradeoffs and untested claims.
- Build conventions declare inputs, clean reconstruction and dependency checks.
  Local examples test replay, contract drift, hidden inputs and forbidden imports.

Existing table and Forebrief payload formats remain valid. The architecture
history checker still does not inspect code dependencies. Examples establish
their local contracts, not reliability or adoption across other projects.

## 0.30.0 — 2026-11-18

Installed tools now check the boundaries between kit adoption, team reservations
and local execution. Pending choices have a read-only view for the engineer.

- Kit installation refuses existing unmanaged files, including dependencies,
  before copying. Installed team tools use manifest provenance for the kit pin.
- Team-bound local work checks a fresh, live reservation before execution and
  handoff, and after commands. Workers inherit the coordinator's binding.
  Disconnection, expiry and takeover cannot supply valid handoff evidence.
- `ledger.py decisions` groups matching choices, retains conflicting options,
  shows affected tasks and review dates, and lists independent work candidates.
- Audit ledgers declare their current round. The gate checks missing structure,
  rounds without new findings and open serious findings at the round cap.
- Integration tests exercise installed tools from claim through handoff, plus
  collisions, disconnection, expiry and takeover.
- Synthetic evaluation adds undisclosed access blockers, delayed answers and
  interrupted sessions. Version comparisons require repeated trials with matched
  simulator, prompts and model configuration, and retain failed trial IDs.
  Both protocol versions passed six exploratory trials; no advantage was observed.
  Earlier pilots with an ambiguous API contract remain in the report.

Compatibility: add `Audit round: N` to existing findings ledgers. A nondefault
cap needs `Round budget: N, <decision>` matching the launcher. Reclaim local
team tasks created before this release to record their team binding.
Long commands are checked at their boundaries; expiry does not kill them.
Work candidates still need normal validation. Synthetic comparisons do not
establish production reliability or a statistically significant improvement.

## 0.29.0 — 2026-11-18

Audit counterexamples exposed gaps in lease renewal, archival, kit installation,
blocker retention and CI handoff. This release checks those transitions and adds
synthetic agent trials.

- Triggered, team collaboration: renew and takeover recheck live path conflicts.
  GitHub handoffs require named, completed, successful checks across all pages.
  An external CI adapter that exits nonzero cannot authorize a handoff.
- Triggered, project ledger: archival saves a durable intent before either file
  changes. `ledger.py recover` finishes interrupted archival and refuses concurrent edits.
  Block, resolve and resume commands preserve blocker identities and resolved records.
  Git history checks also cover blockers and archive-only changes. Closure must follow resolution.
- Kit adoption resolves declared dependencies, stages Python startup checks and
  records each file's revision. Partial vendoring cannot relabel older files as
  a new release. Local edits must be reconciled before upgrading.
- Essential, audit policy: review requests produce findings without repairs.
  Authorized repairs use one three-round policy across both skills.
- Optional, agent evaluation: four simulator cases observe escalation, redundant
  questions, independent work and authorized resumption. Four fresh-agent trials
  passed; a separate audit trial found a defect without editing product files.
  An earlier trial exposed a simulator bug; its trace remains in the report.

Compatibility: GitHub handoffs now need `--required-check` for each required check.
Older installation manifests need a full upgrade to establish per-file provenance.
A ledger with an interrupted archive transaction requires `ledger.py recover`.
Synthetic trials are exploratory; they do not establish a production success rate
or an improvement over the previous release.

## 0.28.0 — 2026-11-18

Blocked work now needs a route back to execution. Agents check prerequisites before
dispatch and report blockers as soon as they find them. The coordinator asks the
responsible human with options, consequences and a recommendation, then continues
independent work. A known human decision bypasses retry budgets.

- Essential: the skill, plan handoffs and team guides use one blocker protocol.
- Triggered (projects using the work ledger): tasks record blockers, owners, unblock conditions and resolution evidence in the
  work ledger. Decision blockers also record the question, options and recommendation.
- `project-check.py` rejects blocked tasks without actionable records and resumption
  with open blockers. Its receipt lists open blockers. `ledger.py` applies these rules
  to edits; no separate registry is needed.

Existing blocked tasks need blocker records before the new gate passes. Other tasks
keep their format. The checks validate records; they cannot detect unreported blockers
or prove that an agent asked the human promptly.

## 0.27.0 — 2026-11-14

Project management lacked the iterative cycle, and the process could not improve from
its history. The measurement was also broken. In the one project that metered its tasks,
69 of 71 tasks read zero tokens. Their agents ran Codex sessions rooted at the
repository, while the tasks ran in worktrees, and the meter attributed by directory.
30 metered tasks were absent from the ledger, and no metered task had a feedback event.
So nothing could answer "which agent, at what cost, for which result".

- The meter finds each task's root by the command. The root is the Claude Code session
  given at start, or the session or Codex thread that ran `task-meter.py start TASK`. It
  counts the root and its subagents, by runtime, model and role. In Codex, the model
  includes the provider, so Gemini and OpenRouter models show as such.
- A stop that finds no request records the task as unmeasured and exits 1. A new
  `remeasure` command measures the old zero stops again. On the project above, it
  measured 68 of 70.
- `start` refuses a task that the ledger does not know, so that `insights.py` can join
  each cost with its result. The report flags tasks that share a root at the same time.
- New `insights.py`. It reads the whole history and gives tokens and cost by agent, and
  outcomes by lead model and tier. It also gives cycle time and estimate ratios per
  iteration, and hints where a cheaper model earned a trial. `--check` fails when the meter
  did not measure recent tasks, or when the ledger lacks them. Costs need `kb/work/prices.json`.
- New iterations in the ledger. Each iteration has a goal, dates, and tasks from the
  prioritized backlog. A task of an open iteration needs a priority and a value. A
  project runs one active iteration. A closed iteration needs the engineer's review, a
  retrospective and its carried-over tasks. `ledger.py list --by-priority` shows the
  backlog.
- `retro.py` drafts iteration retrospectives. A `change:` finding names the metric that
  it targets, and the next retrospective shows that metric then and now. A change
  without a metric gets a warning.

`insights.py` does not price tokens by itself, and it cannot tell whether two task
classes are comparable. Its hints are trials, not decisions. A stop scans the
transcripts, and on a large Codex history it takes a few seconds.

Compatibility: `start` now fails for a task absent from an existing ledger. A stop that
finds nothing now exits 1. The meter no longer attributes by working directory.

## 0.26.0 — 2026-11-12

We compared Socrask with roster, another kit for agent teams. We took four ideas. Nothing
checked that a step changed only the files of the approved plan. The audit-and-fix loop
of Phase 5 had no bound. The kit said nothing about the context window. Research
questions could name the answer that the agent wanted.

- New `scope-check.py`. Before a step closes, it compares the files changed since the
  step's base commit with the step's Files. It refuses the others, except `kb/` and
  `.ratchet.json`. The agent reverts the change, or adds the file to the plan with a
  reason, so that the engineer sees it.
- New findings ledger, `templates/kb/reports/findings.md`, and `findings-check.py`. From
  round 2 on, a round that finds a new high finding or reopens one is a strike. Two
  strikes in a row stop the loop: the engineer decides where to route the failure, and
  the ledger records the decision. Past the round cap, an open high finding also goes to
  the engineer. A closed finding needs its evidence.
- Context is a budget. Each phase writes its results to files as it goes, so that the
  next phase or a fresh session can start from the files alone. A subagent does the
  surveys that fill the context, and returns only its conclusion.
- Neutral research. Before research, the agent writes questions that do not name the
  intended change. A research subagent gets only these questions, and answers each one
  with its source.

We did not take roster's hidden wrong answer in the human quiz. It deceives the engineer
whom the kit must align. The check inventory is now at its budget of 70 lines. The
next check must retire or merge another one.

`scope-check.py` cannot tell whether a change inside a declared file stays within the
step's intent. `findings-check.py` cannot tell whether a severity is honest.

Compatibility: the two features are essential. A project that adopts them vendors
`scope-check.py` and `findings-check.py`. `scope-check.py` imports `plan-check.py`.

## 0.25.0 — 2026-11-03

The code rules said what a comment must contain, but not how to explain. They did not
ask for definitions, for reasons, or for the argument of an invariant where the code
relies on it. Nothing stopped an agent from writing a reason that nobody checked. The
rule against history in comments was too strict: a past decision that still shapes the
code needs its explanation.

- New `references/explaining-code.md`. Its standard is code that engineers read to
  learn from, such as Menhir and the GNU C library. It gives thirteen explanation
  moves, each with an example that we wrote. Four moves define before use, argue,
  prove the invariant at the site, and justify a choice where it is made. Three moves
  state the scope of a claim, say what is not known, and give a reading path. Others
  warn of traps, document data, and state the properties of a function. The last ones
  label arguments, cite the source, and keep a dated note on a past decision.
- The reference links to four source files as a reading list. It quotes none of them.
- New explanation pass. When the tests pass, the judgment tier rewrites the explanation
  of each non-trivial changed file, in its own `explain:` commit.
- The Phase 5 cold read asks six questions. A new procedure scores the answers at each
  milestone, so that the retrospective sees the trend.
- New `comment-check.py`. It warns on hollow words ("robust", "properly", "handles edge
  cases") and on comments that hold only KB IDs. `--strict` makes it fail. On one agent
  codebase of 1,657 files, it found 35 comments made only of IDs and 13 hollow words.
- The code rules allow a dated note on a past decision that still constrains the code.
  A comment never gives a reason that nobody checked.
- `code-style.md`, the audit checklist and the methodology state the new rules.

`comment-check.py` cannot find a missing or a wrong explanation. The cold read finds
those.

Compatibility: the feature is essential. A project that adopts it vendors
`comment-check.py`. The check only warns unless the project passes `--strict`.

## 0.24.0 — 2026-11-02

The kit's own tools cost agents tokens that a better interface saves. We measured
200 agent sessions on two projects. The kit had no command to change the work ledger,
so agents wrote 408 Python scripts to change it. Each script had about 1,500
characters, and each one rewrote the whole file. Those ledgers hold 250 to 780 KB,
which is 60,000 to 200,000 tokens if an agent reads one. `kb-lint.py` printed the
same warnings at each run, and agents learned to cut its output with `tail`.

- New `tools/ledger.py`. Agents read and change the ledger one entry at a time with
  `get`, `list`, `set`, `add` and `event`. A read prints one line per entry. Each
  write validates the ledger with the rules of `project-check.py`. It refuses a
  write that makes a coherent ledger incoherent, and it keeps the file format.
- New `ledger.py archive`. It moves closed tasks with finished feedback to
  `kb/work/ledger-archive.json`, with the closed plans and projects that have no live
  child. `project-check.py` reads the archive as part of the ledger.
- `project-check.py` prints a short receipt by default. `--pending` lists the
  unfinished entities.
- `kb-lint.py` prints one line for a warning code with more than three hits: the
  count and the first files. `--all` lists every warning.
- The tool contract adds an output rule: each run lands in an agent's context, so
  output is a cost. A tool that owns a data file is the interface to that file.
- The persistent context says to change the ledger only with `ledger.py`.

On the two ledgers that we measured, the archive moves only 3% of the entries. Most
of their entries are still open or imported. The gain comes from `ledger.py`, which
removes the need to load or rewrite the file.

Compatibility: `project-check.py` no longer prints the `pending` list by default; pass
`--pending` to get it. `--summary` still works, and it is now the default. A project
that adopted the project ledger vendors `ledger.py`; `kit-adopt.py check` fails until
it does.

## 0.23.0 — 2026-11-02

The kit made a check of each rule, but it did not make a tool of each procedure.
Agents applied mechanical changes file by file, edited derived files by hand, and
explored the code again for the same answer. The routing table even sent mechanical
transformations to a model. No KB file listed the project's own tools, so agents did
not know them.

- Rule-following work runs as a tool, not by hand. The model writes the tool once,
  and the reviewer reads its rule instead of each site. The second time an agent does
  an operation by hand, it builds the tool.
- New `references/deterministic-tools.md`. It gives five kinds of tool: check,
  transform, generate, query and run. It says when to build one, and it sets the tool
  contract. A tool is deterministic and idempotent, it has a `--check` mode, and its
  errors name the fix. Each tool has unit tests and a header that stands alone.
- New tool tier in the routing table, below the execution tier. The execution tier
  writes the tools, and the tools do the mechanical work.
- New catalog, `templates/kb/conventions/tools.md`. The new `tool-check.py` fails when a
  project script has no row, or when a row names a missing path, an unknown kind, or no
  test. It skips the kit files that `tools/socrask.json` lists.
- The Phase 5 review asks whether an agent did by hand what a tool does. The milestone
  retrospective asks which operation the agents repeated by hand.
- The persistent context and the audit checklist state the rule.

`tool-check.py` cannot see that an agent edited many files by hand. It cannot tell
whether a tool is deterministic. The review and the retrospective cover those.

Compatibility: the feature is essential. A project that adopts it vendors
`tool-check.py` and starts `kb/conventions/tools.md`. A project with no script of its
own passes without a catalog.

## 0.22.0 — 2026-11-01

The method did not state its order. Agents retired risks during execution: in the first
step of the plan, or in the spikes of the roadmap waves. The full KB came before any
experiment, and nothing sent an experiment's answer back to the design.

- Think slow, act fast, after Flyvbjerg and Gardner's *How Big Things Get Done*. Each
  cycle has five stages: a fast design, a fast preliminary plan, and fast experiments
  that loop back to the design. Then a slow derisked plan, and an efficient execution.
- New Phase 1.5 and `references/derisking.md`. The preliminary plan starts from the
  observable goal and estimates from past tasks of the same kind. Each high risk gets the
  cheapest timeboxed experiment, and the spike code is thrown away. An answer that
  contradicts the design returns to Phase 1. The engineer accepts a risk that no
  experiment can retire, or changes the scope.
- New risk register, `templates/kb/risks.md`. `plan-check.py` fails when a high risk is
  open, when a retired risk cites no evidence, or when an accepted risk cites no decision.
- The stages run in every cycle. A new feature, slice or milestone starts with its own
  design and derisking, never directly at Phase 3.
- Phases 2 and 3 are the slow investment, and the plan covers quality and
  productization. In Phase 4, a surprise is a missed risk: it returns to Phase 1.5.
- The roadmap retires the risks of the first milestone before its approval. Each later
  milestone opens with its own derisking.

`plan-check.py` reads the register only when `kb/risks.md` exists. It does not check
that the list of risks is complete.

Compatibility: a project without `kb/risks.md` passes `plan-check.py` as before.

## 0.21.0 — 2026-10-28

Agents wrote code that an engineer could not read alone. They cut modules into too
many small files. Their comments named KB IDs but did not explain the code. Their
comments paraphrased each line and did not give the idea. Many modules had no unit
tests. The kit rules caused part of this, and `conventions/code-style.md` had no
template.

- Cohesion decides module boundaries, not size. `component-design.md` adds a merge
  test to the split test: two files that a reader must open together, or that always
  change together, are one concept.
- Four code rules in Phase 4, for an engineer who opens only the file. Cohesion
  decides the boundaries. The file explains itself: write the claim in words, then the
  KB ID. Literate at the right level: the header gives the problem, the approach and
  the invariants. The comments name the phases of an algorithm, not each line. Each
  module has unit tests, one per case of its contract.
- Garden before you change. Before an agent changes a file in poor state, it adds
  characterization tests if needed, refactors without a change of behavior, and
  commits this alone. The budget is about the effort of the change. A larger rework
  goes to the roadmap.
- A new Phase 5 audit, the cold read: a fresh reviewer gets the changed file only and
  must explain what it does, how and why. Each gap is a finding.
- New template `templates/kb/conventions/code-style.md`. The audit checklist and the
  testing strategy replace the per-file test quotas with unit tests per contract case.

No script checks these rules. The review and the cold-read audit check them.

Compatibility: no tool changed. Existing projects can copy the new template into
`kb/conventions/`.

## 0.20.0 — 2026-10-27

The harness improves only if someone looks at how it behaved. The meter measured
tokens per task, but not the tool calls or the checks that failed, and no step
looked at these numbers together.

- Optional: `task-meter.py stop` also counts tool calls and their errors. It
  counts the runs and failures of each harness script under `tools/` or
  `skills/<skill>/`, in Claude Code and Codex sessions. It keeps only names and
  counts, never arguments or output.
- Triggered by a roadmap: a harness retrospective at each milestone. The new
  `tools/retro.py draft <milestone> --write` writes the numbers of the milestone
  into `kb/work/retros/`. The numbers are first-attempt acceptance, repair loops,
  tokens per task against the previous milestone, tool errors, and the failure
  rate of each script and gate.
- Each finding gets a disposition: `change:`, `reject:` or `kit:`. `retro.py
  check` fails on a completed milestone without a `retrospective` file, and on a
  finding without a disposition.
- `retro.py record` writes each local gate result to a journal in the Git
  directory. Git does not version this journal. The kit's `ci-local.sh` records
  each gate.
- The tool does not judge a cause or a fix. It cannot tell a check that caught a
  defect from a check that failed for nothing. Gates that run only in a remote CI
  do not reach the journal.

Compatibility: existing meter files report unchanged. A project without
milestones in its ledger passes `retro.py check`.

## 0.19.0 — 2026-10-26

Found on a real adopter. The engineer stated a method rule, and the agent saved it
only to its own memory. Other agents and engineers never read that memory.

- Essential: project rules live in the KB. The new template
  `kb/conventions/method.md` holds the rules the engineer states about the project.
  Each rule `M<n>` has an `Origin:` and an `Enforced-by:` line. `kb-lint.py` fails a
  method rule without a channel, as it does for a property.
- The `CLAUDE.md` template adds the routing rule: the engineer's rules about the
  project go to the KB, in the same commit. Agent memory keeps only preferences about
  the person.
- `references/knowledge-base.md` gives the ladder for a project rule. First the KB,
  then its check, then a project skill when the rule is a recurring procedure. Last,
  a kit proposal when the rule holds beyond the project.
- Optional: a new user-level hook, `memory-route.py`, runs after the agent saves a
  feedback or project memory in a KB project. It asks the agent to move the rule to
  the KB. It never blocks.
- Triggered: no case leak. An agent must never make a general rule specific so that
  an acceptance case passes. New `case-leak-check.py` refuses production code that
  names a declared case, by ID or by fixture stem. The review asks about the forms
  that name nothing, such as a value copied from the case's data.
- The hook cannot see whether the agent moved the rule. `case-leak-check.py` cannot
  see a special case that names nothing.

Compatibility: existing KBs pass unchanged. A rule ID `M<n>` outside
`kb/conventions/method.md` stays free of the new check.

## 0.18.0 — 2026-10-26

A de Bruijn kernel makes a proof affordable: only the small checker must be right.
The kit said "run the proof in an assistant" but did not say when, or how the
proof stays true.

- Triggered: formal assurance. `references/formal-assurance.md` gives each kernel a
  level. At A0, tests check the checker. At A1, a Rocq or Lean proof covers the
  model, and differential tests link the code to it. At A2, extraction from the
  proof produces the checker.
- The architecture review decides each promotion with the engineer. A candidate is
  critical, has a decidable specification and is stable. The proof work is a roadmap
  task on the judgment tier, beside the slices.
- `core-check.py` reads optional `Assurance`, `Proof` and `Proved at` columns. It
  refuses an A1 or A2 claim when a proof file or the commit does not exist. It
  refuses the claim when the checker, model or proof changed since that commit. It
  refuses a `.v` or `.lean` proof that admits a goal, or that declares an axiom
  absent from the model's `Trusted:` line.
- `core-check.py --report` lists, per kernel, the commits that touched it in a window.
  It names a stable A0 kernel as a candidate, and does not fail.
- The engineer reviews the statement; the proof assistant checks the proof.
- `core-check.py` does not build the proof. CI builds it, and in Rocq compares
  `Print Assumptions` with the `Trusted:` line. The admit scan is textual.

Compatibility: a declaration without the new columns reads as A0 and passes unchanged.

## 0.17.0 — 2026-10-24

Found by looking at a real adopter: the ratchet could not be adopted, vendored copies
had no contract, and each release read as "adopt everything".

- Essential: the ratchet starts coarse. `ratchet.py` accepts suite-level obligations
  `S-<name>`: weaker evidence, but a suite that passed can no longer fail or vanish
  unnoticed. New `ratchet-adapt.py` builds results from JUnit XML, TAP or a CI step
  receipt, never from console logs.
- Essential: vendoring has a contract. New `tools/kit-adopt.py` copies kit files byte
  for byte and records revision, tag and hashes in `tools/socrask.json`. Its `check`
  refuses local edits and the pre-rename manifest `tools/agentic-dev-kit.json`.
  `status` lists what changed upstream and which features are new; `upgrade` re-vendors.
- Essential: features have levels. `tools/kit-features.json` marks each feature as
  essential, triggered (with its trigger) or optional. `kb/work/adoption.json` records
  each one as adopted, not-applicable with a reason, or deferred with a task and a
  review date. `check` warns when a deferral passes its date.
- The update notice now asks to adopt by level, not everything. Each changelog entry
  names the level of what it adds.
- `kit-adopt.py` cannot judge whether a trigger holds, and does not merge local edits.

Compatibility: existing vendored copies keep working. To adopt the contract, re-vendor
with `kit-adopt.py vendor`, move local notes from file headers into the KB, delete
`tools/agentic-dev-kit.json`, and write `kb/work/adoption.json`.

## 0.16.0 — 2026-10-23

- Agents optimize locally, so the structure erodes unless someone questions it. An
  architecture review now asks whether the structure still fits the system and the
  product. The procedure is `skills/spec-driven-dev/references/architecture-review.md`.
- `kb/architecture/drivers.md` lists the requirements that shape the structure, and
  the choice that serves each. The overview gets a component table: paths, declared
  dependencies, hidden decision, owned state and authority.
- New `tools/arch-check.py` reads Git history against the component map. It reports
  hidden coupling, scattered changes, hotspots and unmapped files.
- A review is due at each milestone, at each Full change, and when a signal fires.
  It runs with the engineer and ends in an ADR or a "keep" justified per driver.
  `arch-check.py` fails while a due milestone or signal review is missing.
- The harness inventory budget rises from 60 to 70 lines.
- The check finds symptoms; it cannot judge the structure. It cannot detect the
  tier of a change, so the Full-tier review stays a procedure.

Compatibility: projects without `arch-check.py` pass unchanged. A project that adopts
it first adds the component table and the drivers file.

## 0.15.0 — 2026-10-21

- External sources now feed the KB on a cadence: a Slack channel, user feedback,
  Linear or GitHub issues. `kb/work/sources.json` declares each source with an owner,
  the tool that reads it, a cadence, a visibility and a cursor.
- Each sync gives every new item one disposition. It becomes ledger feedback, a fact
  recorded in the KB as `imported-unverified`, a forebrief question, or noise. A
  discussion never changes spec, properties or decisions on its own.
- Each sync writes a digest in `kb/sources/digests/`, one row per item. The KB never
  copies a message verbatim and names no person.
- An internal source cannot feed a KB that the project declares public.
- A new session-start hook lists overdue sources, so the agent syncs them first.
  A project can also schedule an unattended sync that opens a pull request.
- New `tools/source-check.py` enforces this in CI and warns on overdue sources.
  It does not check that items were understood correctly.

Compatibility: projects without `kb/work/sources.json` pass unchanged. The procedure
is `skills/spec-driven-dev/references/external-sources.md`.

## 0.14.0 — 2026-10-20

- Code size is now a review trigger, not a limit. The rule "files under 200 lines,
  functions under 30" goes. A file over about 400 lines, or a function over about 50,
  states in review why it is still one concept. The cohesion test decides.
- KB files keep a 200-line budget, because agents load them whole. `kb-lint` now warns
  (`W-length`) instead of failing the build. `lint-max-lines: N` still documents a
  deliberate exception.
- The audit checklist template follows the same rule.
- The concurrency test of `team-work.py` closes its pipes, which removes the
  `ResourceWarning` noise in CI.

Compatibility: no project fails where it passed before. A KB file over its budget
now passes with a warning.

## 0.13.0 — 2026-10-19

- Agents on different machines or under different engineers can now work on one
  project. New `tools/team-work.py` keeps a claim registry in the Git remote, as
  the ref `refs/socrask/registry`. It needs no server and works with any forge.
- Each registry update is a commit with the previous state as parent. A concurrent
  update fails as a non-fast-forward push and retries, so two claims never overlap.
  The commit history is the audit log.
- Claims carry a lease of four hours by default. An expired lease frees the paths,
  and `takeover` with a reason transfers the task on the record.
- A handoff across machines cites a pull request and CI `success` on the exact commit.
  `integrated` closure needs that commit merged into the default branch.
- Each engineer decides for their own area. `CODEOWNERS` entries for other people
  become a `consult` list; decisions there go to them through forebrief.
- A claim is refused when the agent's kit revision differs from `kb/work/kit-revision`.
- Local coordination is unchanged and nests inside: `agent-work.py claim --team-task T`
  refuses a local claim outside the team claim.
- It does not authenticate engineers beyond Git push access or correct clock skew.

Compatibility: `agent-work.py` works as before without `--team-task`. Teams follow
`docs/team-collaboration.md` to set up CI, branch protection and union merges.

## 0.12.0 — 2026-10-19

- Observability gets a place in the KB: `kb/conventions/observability.md`, from a new
  template. It fixes the event format with a correlation ID, the boundary events of
  each component, and the metrics of critical outputs.
- The production-defect path starts from the events. The agent cites the events that
  locate the defect before it reads code. If none do, the fix adds the missing event,
  and its regression test asserts that the event is emitted.
- Each rejection by a de Bruijn kernel emits an event.
- New `log-check.py`: it fails a log call that names a secret-like value, in any of
  the common languages. A false positive needs a suppression comment with a reason.
  The kit runs it on its own code.
- `SKILL.md` moves its model routing rules to `references/model-routing.md`, and the
  CLAUDE.md template merges the kit gates into one item, to stay within budget.
- `log-check.py` does not see a secret held in a neutrally named variable, or
  personal data. Whether events are emitted at run time needs a test.

Compatibility: projects copy `log-check.py` into `tools/` and run it in CI, with
`--exclude` for test files that hold secrets on purpose.

## 0.11.0 — 2026-10-19

- Complex projects get a roadmap before work starts. It applies to Full work, or to a
  project that needs more than one slice. The procedure is in
  `skills/spec-driven-dev/references/roadmap.md`.
- The roadmap has milestones that are accepted outcomes with acceptance cases.
  It has a schedule of parallel waves around the critical path, weighted by
  `estimate_hours`. It lists execution risks, each with the spike that retires it.
- The data lives in the ledger, on the project. The tables in `kb/roadmap.md` are
  generated from it, so they cannot drift from the ledger.
- The engineer approves the roadmap through a forebrief card. The approval records
  the digest of the roadmap the engineer saw. Any change to the roadmap needs a
  new approval.
- New `tools/roadmap-check.py`: it fails on started work without a current approval.
  It also fails on blocked work scheduled before its spike, dependency cycles,
  milestones without acceptance cases and stale tables.
- It does not check that estimates are right or that the risk list is complete.

Compatibility: projects without a `roadmap` entry pass unchanged. Projects copy
`tools/roadmap-check.py` and run it in CI.

## 0.10.0 — 2026-10-18

- Ten component design principles, in
  `skills/spec-driven-dev/references/component-design.md`:
  1. general and composable components, extracted at the second real use;
  2. don't repeat yourself;
  3. information hiding behind interfaces;
  4. a de Bruijn kernel for each critical output;
  5. minimal, segmented state, and destructive operations only with a reason;
  6. illegal states unrepresentable: parse at the boundary, then trust the type;
  7. least authority;
  8. determinism and idempotence;
  9. versioned data formats with migrations;
  10. structured logs at component boundaries.
- The architecture overview lists, per component: interface, hidden decision,
  owned state and authority. `kb/architecture/critical-core.md` declares each kernel.
- New `core-check.py`: it fails a kernel whose checker files or specification are
  missing, or whose checker exceeds its line budget.
- `plan-check.py` now refuses an execution-tier step that touches a kernel file.
- The Phase 5 review adds one question per principle. Most principles depend on
  the language, so the review checks them, not a script.

Compatibility: projects copy `core-check.py` beside `plan-check.py` in `tools/`.
Projects without `critical-core.md` pass `plan-check.py` unchanged.

## 0.9.0 — 2026-10-18

- Tokens and time are now measured per task. `tools/task-meter.py start` and
  `stop` mark a ledger task. The meter adds up the token usage that Claude Code
  or Codex recorded between the marks, subagents included.
- It reads only usage numbers and timestamps, never message content. Results go
  to `kb/work/meter.jsonl`, committed with the task.
- `task-meter.py report` shows per task: tokens by class, active and wall-clock
  time, and budget against actual. From the ledger, it adds the first result,
  failed observations and time to acceptance.
- A task over twice the median of its tier is an outlier. `report --check` fails
  until the outlier has a retrospective: its cause and one harness or KB fix.
- Plan steps can carry an optional `Budget:` field. `plan-check.py` checks its format.
- There is no token budget gate, because a gate rewards skipping verification.
  The meter does not price tokens or tell useful tokens from wasted ones.

Compatibility: opt in per project by copying `tools/task-meter.py` into `tools/`.
Existing plans pass unchanged. Without a session ID (Codex), concurrent agents
need separate worktrees.

## 0.8.0 — 2026-10-13

- Agents now learn about new kit releases. `tools/update-check.py` runs from a
  session-start hook and compares the installed release tag with the newest tag
  on the kit's `origin`. It checks the network at most once a day.
- When a newer release exists, the agent proposes the update once per session.
  It summarizes the changelog entries in between, and updates only with consent.
  The update is a fast-forward to the release tag, then `sync-skills.sh --check`.
- The script stays silent when the kit is current, offline or untagged. It always
  exits 0, so a failed check never blocks a session.

Compatibility: opt in per user. Merge `templates/settings/kit-update.settings.json`
into `~/.claude/settings.json`. The notice reaches new sessions only.

## 0.7.0 — 2026-10-13

- The design stays proof-ready without a proof assistant. At any time, someone can
  start a Rocq or Lean proof of the underlying model, and the code maps onto it.
- Each stateful subsystem gets a model in `kb/models/`: state, operations,
  invariants `I<n>`, a refinement map and proof notes. The new template is
  `templates/kb/models/_TEMPLATE-MODEL.md`.
- Every plan step carries a `Proof:` sketch. An execution step cites an existing
  model invariant and gives an `Argument:` and a `Refinement:`. A step with no
  behavior change writes `Proof: none: <reason>`. `plan-check.py` checks this shape.
- Design rules keep code close to the model: a pure core, explicit state, total
  functions and one entry point per operation. Breaking the refinement map needs an ADR.
- Each cited invariant gets a property-based test named by its ID. An agent stops
  and fixes the sketch when the code needs an argument the sketch does not give.
- A sketch is not a proof. The script checks that the sketch exists and cites a real
  invariant. It does not check the argument.

Compatibility: existing plans fail `plan-check.py` until every step has a `Proof:`
field. Projects without models start with `Proof: none: <reason>` on each step,
then add models one subsystem at a time.

## 0.6.0 — 2026-10-13

- Human-facing artifacts now follow a writing standard: the rules of ASD-STE100,
  Simplified Technical English. The project glossary replaces the STE dictionary.
  The standard is in `docs/writing-standard.md`.
- New `ste-check.py`: it fails a sentence over 25 words, or over 20 in a numbered
  procedure. It also fails a word that the glossary rejects with `Not:`.
  It warns on *should*, *may*, *might* and on the passive voice.
- The plan exit gate runs `ste-check.py` on `kb/plan.md`. Forebrief card text and
  the kit's newest changelog entry follow the same standard.
- The checks are structural. The kit uses no readability score. The script does
  not check that a sentence says one thing or that the reader can act on it.

Compatibility: projects copy `ste-check.py` into `tools/`. Existing plans can fail
on long sentences until someone shortens them. Glossary entries without `Not:`
behave as before.

## 0.5.0 — 2026-10-09

- Phase 3 plans now mark each step's tier: `execution` or `judgment`. An execution step
  settles every choice in the plan: files, interfaces, one checking command per
  acceptance criterion, what is out of scope, and when to hand off. The format is in
  `skills/spec-driven-dev/references/execution-ready-steps.md`.
- New `plan-check.py` gate: it refuses a step with no tier or no checking command. It
  also refuses an execution step with a missing field, or with open-choice wording
  ("choose", "TBD", "as needed", ...) outside its scope, hand-off and unknown fields.
- For execution steps, the plan-simulation subagent now runs on the execution model.
  Any question it raises means the step is not ready. Execution agents end an attempt
  rather than settle an open choice.
- `plan-check.py` checks the shape of a step only. It does not show that the choices are
  right or that a command tests its criterion. It also does not show that the execution
  model can handle the task class: the capable-reference rule still applies.

Compatibility: projects adopting the gate vendor `plan-check.py` into `tools/` and add
`Tier:` and the execution fields to `kb/plan.md`. Existing plans fail the gate until
every step declares a tier.

## 0.4.1 — 2026-10-08

- Add `sync-skills.sh --expected-revision <full-commit-sha>` to refuse a different
  source HEAD or Git-visible changes anywhere in the kit before changing host links.
  Empty pins are refused. Shared instructions and tools are covered alongside skills.
- Preserve link-only checking when the option is omitted. The revision check is
  point-in-time: Git-ignored files and concurrent mutations are outside its guarantee;
  it does not prove release publication or what an active agent has loaded.
- Clarify forebrief cards: each option states its effect on the plan and who acts.
  Document human review evidence and forbid agent-authored UI confirmations.

Compatibility: existing installation commands are unchanged. Projects with a declared
kit revision opt in with `--check --expected-revision <full-commit-sha>` and keep
publication, installation and executed agent adoption as separate evidence.

## 0.4.0 — 2026-10-06

- Phase 1 asks more of the right questions: an assumption ledger (`kb/assumptions.md`)
  records every unsettled choice, an independent subagent writes its own questions each
  round, an overridden default forces another round, and `assumption-check.py --exit`
  replaces "the user confirms" as the exit gate. Slices check the ledger before planning.
  The ledger's completeness remains unchecked: a choice nobody noticed has no row.
- Renamed to Socrask: the public repository is `yurug/socrask` (formerly
  `yurug/agentic-loop-kit`; GitHub redirects the old URL). Update clones with
  `git remote set-url origin https://github.com/yurug/socrask.git`.
- Primitives: choose the perception before the renderer. New rail, lanes and layers
  entries, a visual-language reference and composition specs; diagrams are reserved
  for topology. Package paths move from `@backbrief/primitives` to `@brief/primitives`.

Compatibility: projects already past Phase 1 are unaffected. Projects adopting the exit
gate vendor `assumption-check.py` into `tools/` and create `kb/assumptions.md` from
`templates/kb/assumptions.md`; run it without `--exit` in CI, with `--exit` at Phase 1 exit.
Primitives consumers update imports to `@brief/primitives`.

## 0.3.1 — 2026-10-05

- Preserve prior feedback IDs and event records against a fixed Git rollout commit
  and intervening branch/merge ledger states; deletion cannot hide behind a later commit.
- Reject symlink paths that would compare a different ledger’s history.
- Ignore replacement objects; refuse incomplete or grafted history and report the exact comparison scope.
- Keep snapshot-only imports explicit; adopting projects must wire the history base
  and prove a removed-event refusal through their real CI launcher.

Compatibility: ledger version 1 is unchanged. History checking is enabled by
`--history-base`; without it, the receipt explicitly reports that history was not checked.


## 0.3.0 — 2026-10-04

- Add a versioned project/plan/task/feedback ledger and read-only consistency gate.
- Check captured-request coverage, ownership, next review/action, dependencies and WIP.
- Refuse product closure without matching implementation, delivery and case evidence;
  repeated failed feedback invalidates older acceptance and reopens the same task.
- Expose unverified imported history instead of treating legacy status as acceptance.
- Route the method through the skill, project template, CI self-tests and adoption guide.
- Isolate Git hook environment so repository fixtures run under the same local CI gate.

Compatibility: existing projects opt in by declaring their feedback sources and wiring
`tools/project-check.py` into their actual CI/handoff entrypoint. Historical claims can be
imported explicitly as unverified. A coherent ledger does not prove product acceptance;
source capture, evidence authenticity and semantic review remain the team's responsibility.

## 0.2.0 — 2026-10-02

- Add a read-only user-outcome gate: complete required scenarios, exact contract digest,
  immutable candidate identity observed before/after, freshness and fixture/checker lineage.
- Preserve first-attempt success and recovery separately; compare repeated outcomes with
  a baseline and report total duration/cost without turning an eventual success into a
  clean first attempt. Missing, skipped and unknown cases fail validation.
- Connect feedback to representative state, acceptance evidence and delivery ownership.
  Keep comprehension, implementation, deployment and product acceptance distinct.
- Replace unconditional cheap-model-first routing with demonstrated task quality;
  record auxiliary models and measure total cost per useful result. Scope audits by risk.
- Install/check selected skills for Claude and Codex, preserving unrelated files and
  requiring explicit symlink replacement. Document mailbox ACK plus executed adoption.

Compatibility: the obligation ratchet and existing suites are unchanged. Projects adopt
the outcome gate through an explicit report adapter and promotion command; installation
alone does not wire project CI or establish product success. Reports are declarations,
not authenticated attestations. No live product or model default is changed by this release.

## 0.1.0 — 2026-09-25

First tagged release: concurrent local worktrees with explicit ownership and
human checkpoints.

- Add atomic path claims, shared-resource leases, commit-bound technical handoffs,
  coordinated integration, and explicit interrupted-command recovery.
- Connect Inbrief start disposition and Backbrief final-diff evidence to coordinator
  lifecycle gates; workers use one coordinator for human communication.
- Clarify Laconic as concise, decision-focused communication; persistent personal
  models are opt-in, and questions never automatically demote understanding.
- Replace raw-log ratchet extraction with versioned complete test results, unique
  test IDs, atomic writes and serialized state transitions.
- Add safe personal-repository enrollment, linked-worktree support, staged-path
  guard and preservation of tracked/foreign artifacts.
- Run resolver, alignment, enrollment and concurrent-process regression tests in
  the shared local/CI gate.

Compatibility: raw `ratchet.py --from-log` and implicit stdin are rejected. Migrate
using `docs/ratchet.md`. Collaboration requires POSIX Python 3 and local filesystem
locking. Independent clones/hosts are not coordinated. Human evidence references
are checked for consistency, not authenticated; no claim of automatic comprehension.
