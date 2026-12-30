#!/usr/bin/env bash
# SPDX-FileCopyrightText: 2026 Sebastien Rousseau <sebastienrousseau@users.noreply.github.com>
# SPDX-License-Identifier: Apache-2.0 OR MIT
#
# No unannounced API break. cargo-semver-checks compares the library
# with the version on crates.io. Before 0.1.0 a release may break the
# API, so a break is allowed on one condition: the newest section of
# CHANGELOG.md says **Breaking**, for the people it breaks.
set -euo pipefail
cd "$(dirname "${BASH_SOURCE[0]}")/.."

if cargo semver-checks --package xmlschema --all-features --release-type patch; then
  echo "no API break since the published version"
  exit 0
fi
if awk '/^## \[/ { n++ } n == 1' CHANGELOG.md | grep -q '\*\*Breaking'; then
  echo "the API changes above are announced as **Breaking** in CHANGELOG.md"
  exit 0
fi
echo "::error::the API breaks and the newest CHANGELOG section does not say **Breaking**"
exit 1
