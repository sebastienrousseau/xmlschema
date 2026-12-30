<!-- SPDX-License-Identifier: Apache-2.0 OR MIT -->

# Ecosystem comparison

XSD validation in Rust, and why this crate exists.

## Why this crate exists

Rust has no pure-Rust XSD validator. The options today are:

- **[`libxml`](https://crates.io/crates/libxml)** — bindings to
  libxml2. Complete and battle-tested, but it is C: it needs a build
  toolchain, contains `unsafe`, does not work in WebAssembly, and
  inherits libxml2's CVE stream.
- **Nothing else.** There is no maintained pure-Rust implementation.

For a project already committed to safe Rust — no C toolchain, WASM
targets, an auditable dependency tree — that is not a choice so much as
an absence.

`xmlschema` exists to close it, with the same constraints as the rest
of the suite: `#![forbid(unsafe_code)]`, no FFI, no C.

## Matrix

| Crate | XSD validation | Pure Rust | WASM | Status |
|---|---|---|---|---|
| **`xmlschema`** | ✅ 96.1% of the W3C suite's decided tests | ✅ | ✅ | active |
| `libxml` | ✅ | ✗ (C-FFI) | ✗ | active |
| `quick-xml` | ✗ | ✅ | ✅ | active |
| `roxmltree` | ✗ | ✅ | ✅ | active |
| `xot` | ✗ | ✅ | ✅ | active |

`libxml` remains the more complete implementation. The difference is
what it costs: a C toolchain, `unsafe`, no WebAssembly target, and
libxml2's CVE stream. This crate trades completeness for those.
