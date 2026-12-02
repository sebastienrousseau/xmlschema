<!-- SPDX-License-Identifier: Apache-2.0 OR MIT -->

# Policies

## Minimum supported Rust version

The floor is `rust-version` in `Cargo.toml`, currently **1.89.0**. The
`MSRV` CI job reads it from there and builds with exactly that
compiler, and `scripts/gate.sh` does the same locally.

Development uses one pinned toolchain, **1.98.0**, named in
`rust-toolchain.toml`, so a lint that exists in one release and not
another cannot make a local run and a CI run disagree.

Raising the floor is a deliberate change, recorded in the CHANGELOG of
the release that makes it.

## Versioning

Every member of the oxml family ships the same version number, moving
up by `0.0.1` per release. Sibling crates are pinned exactly (`=`), so
the versions that work together are the ones with the same number.

Before `1.0`, any release may change the public API. A change that
does is called out in the CHANGELOG.

## Dependencies

One runtime dependency, `oxml`, with default features off and only
`std` and `xpath` enabled. A new dependency of any kind needs the
maintainer's explicit approval, recorded in [`adr/`](adr/index.md)
(markdownlint-cli2, a CI-only tool, is the first). `cargo deny` and
`cargo audit` run in CI.
