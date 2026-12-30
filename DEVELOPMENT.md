<!-- SPDX-FileCopyrightText: 2026 Sebastien Rousseau <sebastienrousseau@users.noreply.github.com> -->
<!-- SPDX-License-Identifier: Apache-2.0 OR MIT -->

# Development

Everything CI checks can be run locally, and one script runs all of it.

## Set up

- Rust 1.98.0 (the gate's toolchain) and the MSRV, 1.89.0:
  `rustup toolchain install 1.98.0 1.89.0`.
- Python 3 for the check scripts, Node for the Markdown lint, and
  `rust-code-analysis-cli 0.0.25` for the complexity ratchet.

Or open the repository in the [dev container](.devcontainer/): the
compilers and Node are in the image, and
`bash .devcontainer/setup.sh` adds the tools only the gate needs.

## The gate

```console
bash scripts/gate.sh
```

It runs every check CI runs except the container, reports each failure,
and prints `all green` when there is none. Its steps, in order: publish helper contract, release workflow contract, fuzz license policy, release trust contract, example coverage contract, Scorecard policy, no tracked build dir, fmt, clippy, tests, fuzz seed replay, rustdoc, forbid unsafe, example, examples cover the API, coverage 95%, published figures, package claims, complexity ratchet, SPDX headers, README template, Markdown lint, wasm32 build, doc links, dependency baseline, API breakage, reproducible build, README snippets, MSRV.

## Single checks

| Check | Command |
| ----- | ------- |
| Format | `cargo fmt --all --check` |
| Lint | `cargo clippy --all-targets --all-features -- -D warnings` |
| Tests | `cargo test --all-features` |
| Fuzz seeds | `bash scripts/fuzz-replay.sh` |
| Complexity | `python3 scripts/check-complexity.py` |
| SPDX headers | `python3 scripts/check-spdx.py` |

## Rules

[AGENTS.md](AGENTS.md) has the invariants every change keeps, and
[CONTRIBUTING.md](CONTRIBUTING.md) how to propose one.
