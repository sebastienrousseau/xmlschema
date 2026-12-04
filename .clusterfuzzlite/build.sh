#!/bin/bash
# SPDX-FileCopyrightText: 2026 Sebastien Rousseau <sebastienrousseau@users.noreply.github.com>
# SPDX-License-Identifier: Apache-2.0 OR MIT
#
# Builds the cargo-fuzz targets in fuzz/ for ClusterFuzzLite
# (AGENTS.md 6.1). Each target ships its committed seeds as
# <target>_seed_corpus.zip and, where there is one, a dictionary as
# <target>.dict. The targets and their seeds come from
# scripts/fuzz-seeds.sh, which the gate's replay reads too.
#
# `set` is in the body, not on the shebang line: the build runs this
# through an explicit `bash`, which drops shebang flags.
set -euo pipefail
cd "${SRC:?}/xmlschema"
: "${OUT:?}"

# The base image sets RUSTUP_TOOLCHAIN to its nightly, which wins over
# the stable pin in rust-toolchain.toml; cargo-fuzz needs nightly.
cargo fuzz build -O

triple="$(rustc -vV | sed -n 's/^host: //p')"
built=0
while read -r target; do
  cp "fuzz/target/${triple}/release/${target}" "${OUT}/"
  built=$((built + 1))
  seeds="$(mktemp -d)"
  n=0
  while read -r seed; do
    n=$((n + 1))
    cp "$seed" "${seeds}/seed-${n}"
  done < <(scripts/fuzz-seeds.sh "$target")
  if [[ $n -gt 0 ]]; then
    (cd "$seeds" && zip -q "${OUT}/${target}_seed_corpus.zip" ./*)
  fi
  rm -rf "$seeds"
  for dict in "fuzz/dictionaries/${target}.dict" fuzz/dictionaries/xml.dict; do
    if [[ -f "$dict" ]]; then
      cp "$dict" "${OUT}/${target}.dict"
      break
    fi
  done
  echo "${target}: built, ${n} seed(s)"
done < <(scripts/fuzz-seeds.sh)

# A target list that came back empty would otherwise pass as a build.
if [[ $built -eq 0 ]]; then
  echo "error: no fuzz targets found in fuzz/Cargo.toml" >&2
  exit 1
fi
