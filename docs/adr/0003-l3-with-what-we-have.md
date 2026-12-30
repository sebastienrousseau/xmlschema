<!-- SPDX-License-Identifier: Apache-2.0 OR MIT -->

# 0003. Meet the L3 tier with what the repository already has

- **Status:** Proposed; accepted when the maintainer merges it
- **Date:** 2026-12-30
- **Deciders:** maintainer

## Context

The maintainer asked for every member of the oxml family to meet L3 of
the portfolio standard. That adds packaging, reproducible builds, an API
breakage check, a dependency baseline and a development container that
CI builds. The same standard allows no new dependency without approval
by name.

## Decision

- **`docs/` is the documentation root.** It was `doc/`; the family plan's
  decision D16 moves every member in the same release.
- **Nothing is installed.** This is a library, so there is no binary,
  manpage, completion or distribution package to make; Cargo is how it
  is installed.
- **An API break must be announced.** `cargo-semver-checks`, which oxml
  already runs, compares the library with the published version.
  `scripts/check-api.sh` fails when it finds a break and the newest
  CHANGELOG section does not say **Breaking**.
- **Reproducibility is measured.** `scripts/reproducible.sh` builds in
  two directories and compares the bytes.
- **The dependency set only shrinks.** `scripts/dependency-gate.py` is
  oxml's, unchanged; [DEPENDENCIES.md](../DEPENDENCIES.md) gives the
  reasons.
- **The development container has no features or extra actions.** It is
  one Dockerfile on a base image pinned by digest, built in CI with
  `docker build`.

## Consequences

Each of these is a job in `ci.yml` and a step of `scripts/gate.sh`,
except the container, which needs Docker and runs in CI only. A feature powerset has nothing to combine here: the crate has
no Cargo features.

One L3 requirement is not met by this change: an OpenSSF Scorecard of 9
needs a second person to review changes.
