# Reconstruct artifacts and check actual dependencies

Use this when introducing or changing a build, package, release artifact or
architectural boundary. Record project-specific commands and inputs in
`kb/conventions/build.md`, starting from `templates/kb/conventions/build.md`.

## Clean reconstruction

1. Identify source revision, tool/runtime versions, locked dependencies, generated
   inputs, environment settings and required external access. Declare mutable
   inputs or pin them; separate build-time credentials from artifact content.
2. Build in a fresh workspace containing only declared inputs, without user
   configuration, ambient package paths or files from a previous run. Isolation
   must match the claim: a temporary directory alone does not isolate the host OS.
3. Execute representative checks against the produced artifact in that environment.
   A package that builds but imports an undeclared local module is not reconstructed.
4. State the comparison level: equivalent behavior against named cases, or identical
   bytes for fixed inputs and toolchain. Normalize timestamps, ordering and metadata
   only where the format permits it. Hash equality does not prove correct behavior.

Put these commands in the actual CI/delivery path. If external tooling prevents
full isolation, record the residual input and why the claimed level still holds,
or narrow the claim. Do not claim hermeticity from a green CI badge.

## Check architectural rules against code

For each material forbidden dependency in `kb/architecture/overview.md`, name
the enforcing compiler/module boundary, build rule or language-specific test.
Run it in CI and exercise a deliberate violation to show it rejects that edge.
Prefer existing language tools to a new analyzer. When a rule cannot be checked,
name the review, owner and limitation instead of inventing an automated guarantee.

Keep `arch-check.py` for changes that move together and other history signals.
It does not inspect imports, dynamic loading or runtime connections; a clean
history report does not satisfy a structural dependency rule.

## Executable example and negative controls

The [example builder](../fixtures/engineering-contracts/build.py) accepts two
declared inputs, `domain.py` and `adapter.py`, and writes an uncompressed zip with
fixed metadata. Its local rule permits no imports in the domain module; the
adapter may import the domain. This intentionally small rule is not a universal
dependency policy or analyzer.

Run `python3 tools/test-engineering-contracts.py` from the kit root. The suite:

- builds twice in separate directories and processes with different source mtimes,
  compares archive bytes and runs the extracted artifact in isolated Python;
- shows that a local `local_settings` import works with a developer's extra file,
  but fails when executing the artifact containing only the declared inputs;
- rejects an absent declared input before creating an archive;
- accepts the valid domain, and rejects imports or direct dynamic evaluation in
  mutated domain source through the same build command.

The test uses the host's Python and standard library; it does not reproduce them
or demonstrate cross-platform identity. The syntax check cannot detect arbitrary
alias-based loading or native dependencies. A production project needs tools and
isolation matching its own languages, generated code and runtime.

Sources: [Build Systems and Build Philosophy](https://abseil.io/resources/swe-book/html/ch18.html),
[Dijkstra's THE system](https://www.cs.utexas.edu/~EWD/transcriptions/EWD01xx/EWD196.html).
The executable checks above are a Socrask application of these ideas.
