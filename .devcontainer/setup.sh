#!/usr/bin/env bash
# SPDX-FileCopyrightText: 2026 Sebastien Rousseau <sebastienrousseau@users.noreply.github.com>
# SPDX-License-Identifier: Apache-2.0 OR MIT
#
# The tools only `bash scripts/gate.sh` needs, on top of the image:
# complexity, coverage, fuzzing, the API check, the wasm32 target and
# the W3C suite. They compile from source, so this is run on demand and
# not when the container opens.
set -euo pipefail

rustup toolchain install nightly-2026-10-13 --profile minimal
rustup target add wasm32-unknown-unknown
cargo install --locked rust-code-analysis-cli --version 0.0.25
cargo install --locked cargo-fuzz --version 0.13.2
cargo install --locked cargo-llvm-cov --version 0.9.2
cargo install --locked cargo-semver-checks --version 0.51.0
cargo run --release -p xmlschema-conformance --bin download
echo "ready: bash scripts/gate.sh"
