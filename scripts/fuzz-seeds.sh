#!/usr/bin/env bash
# SPDX-FileCopyrightText: 2026 Sebastien Rousseau <sebastienrousseau@users.noreply.github.com>
# SPDX-License-Identifier: Apache-2.0 OR MIT
#
# The fuzz targets, and the committed seeds each one starts from, in one
# place. The ClusterFuzzLite build zips these as each target's seed
# corpus, and the gate replays them (scripts/fuzz-replay.sh), so the two
# cannot disagree about what a target is checked against.
#
#   scripts/fuzz-seeds.sh          every target named in fuzz/Cargo.toml
#   scripts/fuzz-seeds.sh TARGET   the seed files TARGET starts from
set -euo pipefail
cd "$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"

# Read from fuzz/Cargo.toml, so a new target is built and replayed
# without a second list to keep in step.
targets() {
  awk '/^\[\[bin\]\]/ { bin = 1; next }
       bin && /^name *=/ { gsub(/^name *= *"|"$/, ""); print; bin = 0 }' \
    fuzz/Cargo.toml
}

seed_dirs() {
  echo "fuzz/seeds/$1"
}

if [[ $# -eq 0 ]]; then
  targets
  exit 0
fi
for dir in $(seed_dirs "$1"); do
  if [[ -d "$dir" ]]; then
    find "$dir" -type f | LC_ALL=C sort
  fi
done
