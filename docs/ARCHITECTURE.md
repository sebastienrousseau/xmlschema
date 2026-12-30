<!-- SPDX-License-Identifier: Apache-2.0 OR MIT -->

# Architecture

`xmlschema` turns an `.xsd` into an immutable `Schema` once, then
validates any number of `oxml` documents against it. It performs no
I/O and contains no `unsafe` code (`#![forbid(unsafe_code)]`).

## Data flow

```text
XSD text ──oxml::parse──▶ oxml::Document ──parse.rs──▶ model::Schema
                                                          │
XML text ──oxml::parse──▶ oxml::Document ──validate.rs────┴──▶ Report { violations }
```

1. The schema text is parsed by `oxml` into a tree. `parse.rs` walks
   that tree, enforces XSD's own structural rules on the schema (where
   `xs:annotation` may appear, which children exclude each other,
   identity-constraint shape), and builds the model.
2. `model::Schema` is the whole schema in a form a validator can walk:
   element and attribute declarations, model groups with cardinality,
   simple types with their facets. It is built once and never mutated.
3. `validate.rs` walks a document against the model and collects
   every `Violation` (a positional path and a message) into a `Report`
   rather than stopping at the first.

## Modules

| Module | Holds | Notes |
|---|---|---|
| `model` | The schema model | Narrower than XSD on purpose; what it omits is reported by `support` |
| `parse` | `.xsd` to `Schema`, `SchemaError` | Schema-validity rules live here |
| `resolve` | `SchemaSource`, `NoSchemas` | The caller decides how `xs:import` and `xs:include` locations resolve |
| `datatype` | The 44 built-in datatypes | Each modelled separately, including range-only relatives such as `xs:byte` |
| `pattern` | The `xs:pattern` engine | Anchored, no captures, XSD's own escapes; bounded backtracking |
| `derive` | *Particle Valid (Restriction)* | Subsumption between whole content models |
| `validate` | `validate`, `Report`, `Violation` | Every violation, each with a path |
| `support` | `support::unsupported` | Names what a given schema uses that this crate does not enforce |

## Decisions that shape the code

- **Skip, then report.** An unsupported construct is skipped rather
  than rejected, so the rest of the schema is still enforced.
  `support::unsupported` names what was skipped, and the conformance
  harness counts a test as passed only when the schema was enforced in
  full (see [TESTING.md](TESTING.md)).
- **No I/O.** `parse_schema` resolves nothing. `parse_schema_with`
  asks a caller-supplied `SchemaSource` by `schemaLocation`, so the
  caller's permission model governs every fetch.
- **Own regular-expression engine.** XSD's pattern dialect is neither
  PCRE nor Rust's `regex`; see [PATTERNS.md](PATTERNS.md).
- **Exact sibling pins.** `oxml` is pinned with `=`, because the
  family ships one version and a document crossing the core/schema
  boundary must be one Rust type.

## Workspace

| Path | What it is |
|---|---|
| `src/` | The library |
| `conformance/` | The W3C XML Schema Test Suite harness, with a ratcheted baseline |
| `fuzz/` | `cargo-fuzz` targets |
| `examples/` | Runnable examples, run in CI and required to cover the public API |
| `benches/` | Criterion benchmarks: schema parsing, validation, the pattern engine |
| `scripts/` | The local gate and the contract checks CI runs |
