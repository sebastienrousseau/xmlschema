# Changelog

All notable changes to this project are documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

Every member of the [oxml](https://github.com/sebastienrousseau/oxml)
suite ships the same version number.

## [Unreleased]

### Added

- CI checks that two builds give the same bytes, that no API break goes
  unannounced, that the README's install and Quick Start run and print
  what it shows, that links resolve, and that the development container
  builds and opens in under a minute. `scripts/gate.sh` runs all but the
  container.
- `scripts/dependency-gate.py`: the set of third-party crates, actions,
  images and tools can only shrink.

### Changed

- **The documentation moved from `doc/` to `docs/`.** A link to a file
  under `doc/` on GitHub needs the new path.
- Updated `taiki-e/install-action` 2.91.10.
- The README's images are served from cloudcdn.pro.

### Fixed

- The README's Quick Start is a whole program, and the violations below
  it are the ones it prints. They used to come from a schema and a
  document the README did not show.
- The README says oxml-lsp is a language server, which it has been since
  it gained `--stdio`, and no longer says oxml-cli formats.

## [0.0.22] - 2026-12-09

### Changed

- Depends on the published oxml 0.0.22 (`=0.0.22`), the family's
  release this crate ships with. oxml 0.0.22 fixes GHSA-jxm2-mmgm-ggm5:
  the streaming reader held memory in proportion to the number of
  distinct names in a document.

### Fixed

- **Lockfiles moved off the yanked serde 1.0.229** (and its `serde_core`
  and `serde_derive`) to 1.0.230, which `cargo deny` required.

## [0.0.21] - 2026-12-08

### Added

- **Repository files for contributors and verifiers:** `AGENTS.md`,
  `SUPPORT.md`, `DEVELOPMENT.md`, `.editorconfig`, a local-only
  pre-commit config, a dev container, `KEYS.asc` with the signing keys'
  fingerprints, and `doc/VERIFYING.md`, whose tag, checksum and
  provenance steps were run against v0.0.20. `SECURITY.md` states the
  support period.
- **REUSE-style licensing:** `LICENSES/` holds both licence texts,
  every Rust, Python and shell file carries an SPDX header, and
  `scripts/check-spdx.py` enforces both in the gate and CI.

### Changed

- **serde_json floored at 1.0.157** in the dev-dependencies. Criterion
  pulled 1.0.151, affected by RUSTSEC-2026-0649, RUSTSEC-2026-0650 and
  RUSTSEC-2026-0659, which failed `cargo deny`; benchmarks only, nothing
  in the published crate.
- Depends on the published oxml 0.0.21 (`=0.0.21`), the family's
  release this crate ships with. oxml 0.0.21 fixes GHSA-ccjf-58vf-f66c
  (CVE pending): denial of service through `<!ATTLIST>` defaults,
  quadratic entity expansion and deep serialisation.
- **Tags signed on the CachyOS workstation verify.**
  `.github/allowed_signers` lists its ED25519 key
  (`SHA256:6ikFVl77+EMgfPWWJIlHX5RFh3JMONgPABu/dT6nir8`), and every
  entry names the GitHub noreply address. Earlier tags still verify.

## [0.0.20] - 2026-12-05

### Added

- **Fuzzing on every pull request.** ClusterFuzzLite builds the fuzz
  targets from `.clusterfuzzlite/` and fuzzes the code a pull request
  changes for five minutes, starting from the tracked seeds.
- **The gate replays the fuzz seeds.** `make fuzz-replay`, also a step
  of `scripts/gate.sh`, runs every tracked seed through its target on
  the stable toolchain, without cargo-fuzz, so an input that once
  found a bug stays checked.

### Changed

- Depends on the published oxml 0.0.20 (`=0.0.20`), the family's
  release this crate ships with.
- The ClusterFuzzLite base image moves to its current digest.

## [0.0.19] - 2026-12-03

### Changed

- **No personal email address.** Security and conduct reports go
  through GitHub's private vulnerability reporting, and the Cargo
  `authors` field and SPDX headers name the GitHub noreply address.
  `.github/allowed_signers` keeps the original key's principal, so the
  0.0.17 tags still verify.
- **Provenance on the release page.** Each GitHub release attaches the
  build's SLSA attestation as `xmlschema-<version>.sigstore.json` (check it
  with `gh attestation verify <file> --bundle`) and its in-toto envelope
  as `xmlschema-<version>.intoto.jsonl`. The Checksums block lists every
  attached asset; it used to leave out the `.sha256` file.
- **Scorecard can read branch protection.** The Scorecard analysis uses
  a read-only `SCORECARD_TOKEN` when the secret is set, so the
  Branch-Protection check no longer ends in an internal error.
- **CI on the latest actions and tools.** Every pinned action and
  CI-installed tool moves to its latest release (codeql-action 4.39.5,
  install-action 2.90.12, cargo-deny-action 2.1.5, cargo-audit 0.23.0,
  cargo-llvm-cov 0.9.2 and others), the same in every family repository.
- **Built on the family's 0.0.19.** The `oxml` pin moves
  from `=0.0.18` to `=0.0.19`, published on crates.io, so every
  member of the suite ships the same version.

## [0.0.18] - 2026-12-02

### Added

- **Markdown lint.** markdownlint-cli2 runs in CI (`markdown` job), in
  `scripts/gate.sh` and as `make markdown`, with the rule exceptions
  and their reasons in `.markdownlint-cli2.jsonc` (ADR 0001).
- **Decision records** in `doc/adr/`, starting with the Markdown lint
  dependency and Scorecard publication.

### Changed

- **Release tags may be signed with the maintainer's Secretive key.**
  `.github/allowed_signers` lists it beside the original ED25519 key,
  and the trust test proves an ECDSA signer verifies.
- **The OpenSSF Scorecard score is published.** The workflow uses
  `ossf/scorecard-action` pinned by commit SHA in a job that passes the
  publishing service's checks; the README shows the template's score
  badge (ADR 0002).
- **The README links the family manual** at
  <https://oxmllib.com/schema/>.

- **Built on the family's 0.0.18.** The `oxml` pin moves
  from `=0.0.17` to `=0.0.18`, published on crates.io, so every
  member of the suite ships the same version.

### Fixed

- `doc/MIGRATION.md` skipped a heading level, and `doc/TESTING.md` had
  an unlabelled code fence and a trailing blank line.

## [0.0.17] - 2026-12-02

The oxml family re-syncs on one version: every member ships 0.0.17,
so this crate moves from 0.0.14 (the last published release) to
0.0.17. 0.0.15 was prepared but never tagged or published, and its
changes are folded in here; 0.0.16 was never prepared.

### Added

- A complexity ratchet: `scripts/check-complexity.py` measures every
  function in `src/` with `rust-code-analysis-cli` 0.0.25 (as oxml
  does) against cyclomatic 10, cognitive 15, Halstead difficulty 30
  and 60 lines. `complexity-baseline.tsv` holds the existing
  offenders; CI fails on a new one or a worse one.
- A `wasm32-unknown-unknown` build check in CI and the gate, for the
  WebAssembly support the README claims.
- `scripts/check-readme.py`, run in CI and the gate, holding the
  README to the portfolio template's headings and order.
- Issue forms and a pull request template.
- `doc/ARCHITECTURE.md`, `doc/POLICIES.md`, `doc/COMPARISON.md`,
  `doc/BENCHMARKS.md`, `doc/MIGRATION.md` and `doc/FAQ.md`.

### Changed

- The README follows the portfolio template. Content that did not fit
  a template section moved to `doc/`.
- `check_identities_structure`, the worst function in the complexity
  baseline, is split into three; behaviour is unchanged and the
  baseline drops from 41 to 40 offenders.
- Advance the package, conformance helper and fuzz harness to 0.0.17
  with `oxml = "=0.0.17"`, and refresh the root and fuzz `Cargo.lock`
  files from the published oxml 0.0.17.
- Advance `taiki-e/install-action` from v2.88.0 to v2.90.10 in
  `ci.yml` and `release.yml` (#89, #92).
- Advance `EmbarkStudios/cargo-deny-action` from v2.1.1 to v2.1.4 in
  `security.yml` (#88, #93).
- Advance `github/codeql-action` from v4.39.1 to v4.39.5 in
  `codeql.yml` and `scorecard.yml` (#85, #91).

### Fixed

- A date, time or `g*` value containing a multi-byte character could
  panic the parser (and validation): the timezone check sliced the
  value six bytes from its end, which need not be a character
  boundary. Found by the `parse_schema` fuzzer on `main`; the offset is
  now matched as bytes, and the crashing input is a fuzz seed.
- `make gate` printed "Nothing to be done" and exited 0 without running
  a check: `gate` was declared phony but had no rule. It now runs
  `scripts/gate.sh`.
- The README's FAQ cited `doc/CONFORMANCE.md`, which never existed;
  the migration table said `xs:import` was unsupported; and the example
  table listed one of four examples.
- The fuzz license and Scorecard policy tests asserted one exact
  action revision, so every Dependabot pin bump turned CI red. They now
  require a full 40-character commit SHA pin (and, for cargo-deny, the
  same pin on both graphs) without naming the revision.

## [0.0.14] - 2026-11-01

### Changed

- Align the publishable package, conformance helper, and fuzz harness
  with `oxml = "=0.0.13"`, and refresh the root and fuzz `Cargo.lock`
  files.
- Advance `taiki-e/install-action` from v2.87.30 to v2.88.0 in `ci.yml`
  and `release.yml`.

## [0.0.13] - 2026-10-31

### Fixed

- Align the `taiki-e/install-action` v2.87.30 revision in `release.yml`
  with `ci.yml` (`a4d3f3f761dcd95cce1b72cb61cb6d1963438177`) so the
  post-publish `release-page` job resolves the action, enforced by a
  shared action-pin parity check in `scripts/test-release-workflow.py`.
- Read prerequisite dependency versions in `release.yml` directly from
  `Cargo.toml` metadata rather than assuming the tag string.

## [0.0.12] - 2026-10-31

### Changed

- Align the publishable package, conformance helper, and fuzz harness
  with `oxml = "=0.0.12"`, and refresh the root and fuzz `Cargo.lock`
  files.
- Bound pattern nesting depth, quantifier bounds, and backtracking steps
  in the `xs:pattern` engine to guard against worst-case regular
  expressions while executing single-character repetitions iteratively.
- Refine `Zs`, `Zl`, and `Zp` Unicode general categories, combine
  multi-pattern facets and inherited `simpleType` facets, index
  top-level attributes for `xs:anyAttribute` validation, enforce
  identity-constraint and attribute-order schema rules, and eliminate
  per-element particle clones and repeated XPath compilation.
- Raise W3C XML Schema Test Suite conformance from 95.2% (34,226 pass)
  to 96.1% (34,564 pass) of 35,963 decided tests with zero panics.
- Reach 100.00% line coverage (3,517/3,517) and 100.00% function
  coverage (351/351) across `src/` under `cargo llvm-cov`.
- Include empty `supply-chain/branch-protection` and
  `supply-chain/online-scm` SARIF configurations on pull-request
  Scorecard runs so GitHub Code Scanning compares all three Scorecard
  categories against `main`.
- Advance reviewed `dtolnay/rust-toolchain`, `Swatinem/rust-cache`,
  `taiki-e/install-action`, `github/codeql-action` (v4.39.1), and
  `rust-lang/crates-io-auth-action` (v1.0.6) workflow revisions.

## [0.0.11] - 2026-10-17

### Changed

- Pin Scorecard execution by verified container digest and disable public
  results publication. Retain SARIF artifacts, categorize posture findings
  in GitHub code scanning, and display workflow status instead of a score.

- Permit NCSA only for libfuzzer-sys 0.4.13 in the fuzz workspace;
  retain the root license policy and check both graphs in CI.
- Require an annotated tag signed by the approved public key, with the
  exact project/version subject, and use crates.io Trusted Publishing
  instead of a stored publishing token. Registry configuration still
  requires independent confirmation before tagging.

- Align unpublished harnesses at 0.0.11 and match example coverage to
  exact source paths, with negative regression contracts in local/CI gates.
- Wait for all actual release prerequisites before compiling, propagate
  publication failures and keep the laptop helper dry-run-only.

- Align the publishable package and family dependencies at 0.0.11,
  refresh root/fuzz lockfiles, and retain Rust 1.89.0 as the minimum.
- Validate closed issue/dependency changes against current sources and
  use pinned compiler, coverage, fuzz and audit tools in CI.

- **Breaking: the MSRV is now Rust 1.89.0** (was 1.86.0), one floor
  shared with the maintainer's other Rust crates.
- **The MSRV job checks its toolchain first.** It already set
  `RUSTUP_TOOLCHAIN`; it now also asserts `rustc --version` before
  building.
- **`as_chunks` replaces a suppressed lint** in the conformance
  SHA-256, now that the floor is above 1.88.
- **Lints the new floor enables**: let-chains for nested `if let`s,
  applied as clippy suggests. Behaviour is unchanged.

## [0.0.10] - 2026-10-05

### Changed

- **Upgrade to `oxml` 0.0.10.** Identity-constraint selectors and fields
  evaluate with per-context predicates, as XPath 1.0 specifies; a selector
  such as `.//row/cell[1]` now matches one cell per row.
- **Ecosystem release cycle v0.0.10.** Begin next iteration cycle across the
  entire lockstep suite.
- **Documentation migration.** Migrated website and rendered manual to
  `oxmllib.com/schema` (`oxmllib.github.io`) using the Lucid SSG theme.

## [0.0.9] - 2026-10-04

### Changed

- **Upgrade to `oxml` 0.0.9.** Uses oxml 0.0.9's accelerated SWAR delimiter
  scanning, entity validation memoization, and generational slot
  recycling engine.

## [0.0.8] - 2026-08-29

### Added

- **The examples are measured against the public API.** The README
  claimed the examples covered it; they reached 15 of 31 public
  functions. Three examples close the gap -- datatype ordering and
  comparison, `xs:pattern` compilation, and particles, restriction
  and the reporting of constructs this crate does not enforce.

  The `Examples` job also named one example explicitly, so any added
  later was built and never run; it now discovers them.

### Security

- **`cargo audit` and `cargo deny` now actually run.** The Best
  Practices badge stated they ran against the RustSec advisory
  database. They did not.

  This repository was the worst case, because it *carried* a
  `deny.toml` -- which made the absence harder to see. That file was
  dead twice over: no workflow invoked it, and it was written for
  cargo-deny v1, whose `unlicensed`, `copyleft` and
  `allow-osi-fsf-free` keys were removed in v2. Its `allow` list held
  only `MPL-2.0`, so had it ever run against this crate's MIT/Apache
  dependency tree it would have denied everything.

- Every action pinned by commit SHA, branch coverage gated, CodeQL
  added, and the Developer Certificate of Origin enforced.

## [0.0.7] - 2026-08-28

### Changed

- Built on oxml 0.0.7, which reads a document from any `BufRead`. The
  suite ships one version number across all six crates.

### Fixed

- **The published-figures check read only `README.md`.** doc/TESTING.md
  drifted behind it exactly as the check was written to prevent,
  quoting 95.6% of 34,514 decided where the run gives 95.0% of 35,942,
  and 87.6% coverage where it gives 91.2%. The check now covers both
  documents, and was confirmed by reverting a figure and watching it
  fail.

- The test count stated in `README.md` and doc/TESTING.md said 207
  where the suite has 236. `tests/published_counts.rs` now checks it.

- oxml's conformance was quoted as 2,520 of 2,557 decided; it is
  2,557 of 2,557.

## [0.0.6] - 2026-08-26

### Added

- **A conformance measurement that means something.** The W3C XML
  Schema Test Suite, 39,420 tests, pinned by SHA-256. `support::unsupported`
  audits a schema against what this crate actually enforces, and a
  test counts as a pass only when the schema is enforced in *full* --
  a schema whose constraints were skipped accepts every document, so
  agreeing with the suite proves nothing. On the first run 20,682
  tests would otherwise have counted as passes with nothing checked.
- **Every XSD 1.0 built-in datatype**, each with its own rule.
  `xs:byte` accepted 999; the whole integer lattice was one unbounded
  type; `xs:NCName`, `xs:ID` and `xs:language` were all `xs:string`;
  and `xs:duration`, `xs:time` and the gregorian types did not resolve
  at all.
- **`xs:list` and `xs:union`.** Length facets count *items* on a list.
- **`xs:any`, `xs:anyAttribute`, `xs:all`, `xs:group`,
  `xs:attributeGroup`, `xs:complexContent`, `@ref`, `@fixed`,
  `@nillable` and `use="prohibited"`.**
- **`whiteSpace`, `totalDigits` and `fractionDigits`.**
- **XSD's own structural rules**: annotation placement, mutually
  exclusive children, Element Declarations Consistent, facet values
  belonging to their base type, and duplicate attribute names.
- **Particle Valid (Restriction)** -- the subsumption relation between
  content models, in `derive`.
- **Benchmarks**, in three groups. There were none, so no performance
  claim about this crate could be checked.

### Fixed

- **Patterns were compiled once per value rather than once per
  schema**, which cost more than matching did: `validate/faceted_1000`
  886 us to 290 us.
- **XSD's regex dialect**: `\i`, `\c`, `\p{...}`, and character class
  subtraction `[A-[B]]` -- which the specification uses to define its
  own name types, so no `NCName` pattern compiled.
- **`\d` is `\p{Nd}`**, not `[0-9]`, and `\s` is four characters
  rather than Unicode whitespace.
- **Bounds apply to dates, times and durations.** Stored as `f64`,
  every temporal bound was silently dropped.
- **Decimals compare exactly**, not through an `f64` that cannot tell
  `999999999999999998` from `999999999999999999`.
- **A schema declaring no top-level element is valid** -- it exists to
  be imported -- and an unresolvable `ref` is unenforceable rather
  than invalid.
- **A schema that inlines a type twice per level is refused** rather
  than expanded: 24 levels is sixteen million particles from a few
  kilobytes.

### Changed

- `Facets::pattern` holds a compiled `Pattern`; bounds are held
  lexically; `Content::Simple` is boxed.

  Measured against the suite: pass rate 71.7% to **95.6%**, coverage of
  the suite 27.0% to **87.6%**, zero panics throughout.

## [0.0.5] - 2026-08-24

### Changed

- Built on oxml 0.0.5, which completes `XPath` 1.0: all thirteen axes
  and all 27 functions.

  **One behaviour change reaches expressions passed through this
  crate.** A function name outside the specification's library, or a
  call with the wrong number of arguments, used to compile and evaluate
  to an empty node-set. Both are now compile errors, reported with an
  offset. `starts-with("abc")` answered `true` before, because the
  absent argument read as the empty string.

  Six functions that previously answered `""` now work:
  `substring-before`, `substring-after`, `translate`, `name`, `id` and
  `lang`. So do the `following`, `preceding` and `namespace` axes.

## [0.0.4] - 2026-08-24

### Changed

- Built against `oxml` 0.0.4, which resolves XPath namespace prefixes,
  normalises line endings and attribute values, and reaches 98.6% of
  decided W3C conformance tests. This crate has no expression surface,
  so nothing here changes for callers.

## [0.0.3] - 2026-08-22

### Added

- **XSD validation.** The crate now does what its name says. Parse an
  `.xsd` into a schema model, validate a document against it, and get
  back every violation with the path to the element it concerns.

- **A schema parser** covering elements, `xs:sequence`, `xs:choice`,
  cardinality (`minOccurs` / `maxOccurs`, including `unbounded`),
  attributes with `use="required"`, named top-level simple types, and
  inline simple and complex types.

- **Nine built-in simple types** — string, boolean, decimal, integer,
  non-negative integer, double, date, dateTime, anyURI — and nine
  restriction facets: `enumeration`, `pattern`, `length`, `minLength`,
  `maxLength`, `minInclusive`, `maxInclusive`, `minExclusive`,
  `maxExclusive`.

- **A regular-expression engine for `xs:pattern`.** XSD patterns are a
  dialect of their own: always anchored, no capture groups, and their
  own character-class escapes. Rather than depend on a general regex
  crate and then explain which parts do not apply, this implements the
  subset XSD defines — literals, `.`, classes with ranges and
  negation, `\d \D \w \W \s \S`, groups, alternation, and the `? * +`
  and `{n}` `{n,}` `{n,m}` quantifiers.

- **Diagnostics that collect rather than short-circuit.** A caller
  fixing a document wants the whole list, not to re-run the validator
  after each edit. Each violation carries a path such as
  `/invoice/line[2]/@currency` and a message naming what was expected.

### Changed

- **Depends on [`oxml`](https://github.com/sebastienrousseau/oxml)**
  for parsing and tree traversal. A validator needs a document model
  before it needs validation rules, which is where that work went
  first.

- `#![forbid(unsafe_code)]`, inheriting oxml's posture: no entity
  expansion, so XXE and billion-laughs are foreclosed by construction
  in a crate whose whole job is reading untrusted documents.

### Removed

- The 935-line private data model from `0.0.1`, which had **no public
  API** — every type in it was private, so nothing could be
  constructed or called from outside the crate.

- The `build.rs` and bundled `XMLSchema.xsd` it used, both unreferenced
  by the rewrite.

## [0.0.1] - 2023-02-18

### Added

- Initial release: a partial data model of the XSD schema language,
  with no public API.

[0.0.3]: https://github.com/sebastienrousseau/xmlschema/releases/tag/v0.0.3
