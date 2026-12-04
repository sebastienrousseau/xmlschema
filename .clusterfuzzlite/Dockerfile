# SPDX-FileCopyrightText: 2026 Sebastien Rousseau <sebastienrousseau@users.noreply.github.com>
# SPDX-License-Identifier: Apache-2.0 OR MIT
#
# ClusterFuzzLite's build image for Rust (AGENTS.md 6.1), pinned by
# digest so the tag cannot change what builds; Dependabot moves it.
FROM gcr.io/oss-fuzz-base/base-builder-rust:v1@sha256:04d8f7402b077287a508306c1c16a2eddef2bcf99f12b6bb0cf7b3e00d904b23
COPY . $SRC/xmlschema
WORKDIR $SRC/xmlschema
COPY .clusterfuzzlite/build.sh $SRC/
