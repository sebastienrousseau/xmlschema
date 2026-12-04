#!/usr/bin/env bash
# SPDX-FileCopyrightText: 2026 Sebastien Rousseau <sebastienrousseau@users.noreply.github.com>
# SPDX-License-Identifier: Apache-2.0 OR MIT
#
# Replays every committed fuzz seed through its target (AGENTS.md 6.1),
# with neither cargo-fuzz nor a nightly compiler: libfuzzer-sys builds
# on the pinned stable toolchain, and a libFuzzer binary given files
# runs each one once and exits. A seed that panics a target makes it
# exit non-zero, so an input that once found a bug stays checked here
# after it is committed to fuzz/seeds/<target>/.
set -euo pipefail
cd "$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"

cargo build --manifest-path fuzz/Cargo.toml --release --locked --quiet

log="$(mktemp)"
trap 'rm -f "$log"' EXIT
status=0
while read -r target; do
  seeds=()
  while read -r seed; do
    seeds+=("$seed")
  done < <(scripts/fuzz-seeds.sh "$target")
  if [[ ${#seeds[@]} -eq 0 ]]; then
    echo "${target}: no committed seeds"
    continue
  fi
  if "fuzz/target/release/${target}" "${seeds[@]}" > "$log" 2>&1; then
    echo "${target}: ${#seeds[@]} seed(s) replayed"
  else
    echo "${target}: FAILED"
    tail -20 "$log"
    status=1
  fi
done < <(scripts/fuzz-seeds.sh)
exit "$status"
