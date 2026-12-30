#!/usr/bin/env bash
# SPDX-FileCopyrightText: 2026 Sebastien Rousseau <sebastienrousseau@users.noreply.github.com>
# SPDX-License-Identifier: Apache-2.0 OR MIT
#
# Build twice in two directories and compare the bytes: the crate
# archive crates.io receives, and the release binary when the crate has
# one. What is built is what git tracks (the index), so stage first.
set -euo pipefail
cd "$(dirname "${BASH_SOURCE[0]}")/.."

work="$(mktemp -d "${TMPDIR:-/tmp}/reproducible.XXXXXX")"
trap 'rm -rf "$work"' EXIT
crate="$(sed -n 's/^name = "\([^"]*\)"/\1/p' Cargo.toml | head -1)"
bin="$(sed -n '/^\[\[bin\]\]/,/^name/s/^name = "\([^"]*\)"/\1/p' Cargo.toml)"

build() {
  local dir="$work/$1"
  git checkout-index --all --prefix="$dir/"
  cd "$dir"
  # A shared target directory or a compiler cache in the environment
  # would make the second build a copy of the first.
  export RUSTC_WRAPPER=
  export CARGO_TARGET_DIR="$dir/target"
  cargo package --locked --no-verify --allow-dirty --quiet -p "$crate"
  (cd target/package && sha256sum -- *.crate)
  if [ -n "$bin" ]; then
    RUSTFLAGS="--remap-path-prefix=$dir=/build" \
      cargo build --release --locked --quiet
    (cd target/release && sha256sum -- "$bin")
  fi
}

(build a) > "$work/a.sums"
(build b) > "$work/b.sums"
cat "$work/a.sums"
diff "$work/a.sums" "$work/b.sums"
echo "both builds are identical"
