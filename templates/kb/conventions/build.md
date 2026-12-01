---
id: build-conventions
type: constraint
summary: Declared build inputs, clean reconstruction, artifact checks and dependency enforcement.
domain: conventions
last-updated: YYYY-MM-DD
related: [architecture-overview, testing-strategy, tools]
---

# Build and dependency checks

## Applicability
[The artifact/build/boundary covered. Omit irrelevant fields for interpreted or
unpackaged projects; state how source and runtime are reproduced instead.]

## Declared inputs
- Source revision and generated inputs: [identities and generation commands]
- Toolchain/runtime and dependency versions: [pins, lockfiles, verification]
- Environment and external access: [required settings, credentials handling,
  mutable inputs, caches and what the clean build excludes]

## Reconstruction command and evidence
- Clean workspace command: [only declared inputs; isolation boundary and limits]
- Build and artifact validation commands: [commands wired into CI/delivery]
- Comparison: [equivalent behavior on named cases / byte identity for fixed inputs]
- Evidence: [revision, toolchain, commands, artifact identifiers, actual outcomes]
- Exceptions: [residual host inputs, justification, owner and review trigger]

## Dependency enforcement
For each material rule in `architecture/overview.md`:
- Rule and enforcing compiler/build/test command: [what dependency is refused]
- Negative control: [a deliberate violation that this command rejects]
- Limits: [dynamic/generated/native edges not covered; review owner and trigger]

## Related files
- `architecture/overview.md` -- structural rules
- `conventions/testing-strategy.md` -- artifact behavior checks
- `conventions/tools.md` -- maintained command inventory
