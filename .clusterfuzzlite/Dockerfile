# SPDX-FileCopyrightText: 2026 Sebastien Rousseau <sebastienrousseau@users.noreply.github.com>
# SPDX-License-Identifier: Apache-2.0 OR MIT
#
# ClusterFuzzLite's build image for Rust (AGENTS.md 6.1), pinned by
# digest so the tag cannot change what builds; Dependabot moves it.
FROM gcr.io/oss-fuzz-base/base-builder-rust:v1@sha256:7b4e08f06ddb4aa715002abe8c24253d6304b52536ac027cd245134fafb44d37
COPY . $SRC/xmlschema
WORKDIR $SRC/xmlschema
COPY .clusterfuzzlite/build.sh $SRC/
