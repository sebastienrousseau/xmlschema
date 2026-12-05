# SPDX-FileCopyrightText: 2026 Sebastien Rousseau <sebastienrousseau@users.noreply.github.com>
# SPDX-License-Identifier: Apache-2.0 OR MIT
#
# ClusterFuzzLite's build image for Rust (AGENTS.md 6.1), pinned by
# digest so the tag cannot change what builds; Dependabot moves it.
FROM gcr.io/oss-fuzz-base/base-builder-rust:v1@sha256:47c4d217c0dc7d81f4bf36a8a8ee2ed2127ddfd435b5affe2056d7de9c218dca
COPY . $SRC/xmlschema
WORKDIR $SRC/xmlschema
COPY .clusterfuzzlite/build.sh $SRC/
