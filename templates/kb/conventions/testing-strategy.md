---
id: testing-strategy
type: constraint
summary: Test observable contracts with real dependencies or justified doubles, and retain upgrade checks.
domain: conventions
last-updated: YYYY-MM-DD
related: [properties-index, by-task]
---

# Testing Strategy

## One-liner
Test observable contracts with evidence appropriate to each dependency and risk.

## Scope
Covers: test levels, doubles, dependency upgrades and property traceability.
Does NOT cover: specific test implementations (those live in `tests/`).

## Test levels

### Unit tests
- Exercise each module's public contract directly; organize tests by behavior.
- Prefer a real dependency when it is fast, deterministic and suitably isolated.
- Use a fake when isolation or cost requires it; check its relevant behavior against
  the same contract as the real implementation. Record unsupported behavior.
- Use a typed mock for a specific interaction or failure, such as a lost reply.
  Mock assertions are not evidence of a provider's actual behavior.
- Refactoring private functions should not require rewriting unchanged behavior tests.

### Integration tests
- Test module interactions with real (or near-real) dependencies
- For an external integration, validate the used contract against the real API in
  an authorized, controlled environment; prefer read-only probes when sufficient.
  Missing access leaves this evidence pending, not replaced by mock success.
- Mocks passing does NOT guarantee the real integration works

### Property-based tests
- For critical invariants, use randomized inputs
- Name with property reference: `"P4: roundtrip preserves all fields"`
- Group in describe blocks: `describe("P2: No data loss")`

### Edge-case tests
- Every T-entry from `properties/edge-cases.md` must have a dedicated test
- Test boundary conditions: empty inputs, unicode, very large inputs, malformed data

### Error-path tests
- Test promised error results or exceptions and user-visible messages where contractual.
- Verify propagation and recovery at the boundary that owns the failure.

## Naming convention
Every test name starts with the property or spec reference it verifies:
`"P4: frontmatter->remote->frontmatter roundtrip preserves all fields"`

## Unit tests
Each module has unit tests that call its interface directly, without the rest of the
system. Each case of its contract has a test: each kind of result, each error, each
boundary value. Acceptance and end-to-end tests do not replace them. When an integration
test finds a defect, add a unit test in the module where the defect is.

## Dependency contracts and upgrades

In each relevant `external/<sdk>.md`, retain the provider/version, behaviors relied
on, contract command, last evidence and known limits. Keep focused learning tests
for pagination, ordering, cancellation or other used semantics; run them on upgrades.
Throwaway spike code stays disposable: rewrite a useful probe as a maintained test.
If behavior changes, stop dependent promotion and reconcile the adapter or contract.

## Coverage and maintenance

Map each property to tests of its outcomes, failure paths and meaningful boundaries.
Use coverage to find gaps, not as proof or a quota of tests per function/property.
Record any project-specific threshold with its risk-based reason. Preserve existing
ratchet obligations; retiring a redundant test or threshold needs a recorded reason.

The kit's `python3 tools/test-engineering-contracts.py` demonstrates a real SQLite
store, a memory fake checked against the same contract, a mocked notification
failure and a deliberately changed provider rejected by that contract. Its fake
does not model durability; the real-store test checks replay after reopening.

Sources: [Test Doubles](https://abseil.io/resources/swe-book/html/ch13.html),
[Unit Testing](https://abseil.io/resources/swe-book/html/ch12.html),
[Clean Code, Boundaries](https://www.oreilly.com/library/view/clean-code-a/9780136083238/chapter08.xhtml).

## Agent notes
> When writing tests, always check `properties/INDEX.md` first to identify which properties
> the module under test must enforce. Missing property coverage is a test gap.

## Related files
- `properties/INDEX.md` -- what must be tested
- `properties/edge-cases.md` -- boundary conditions to cover
- `spec/error-taxonomy.md` -- error types to test
