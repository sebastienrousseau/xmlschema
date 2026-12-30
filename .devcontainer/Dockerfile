# SPDX-FileCopyrightText: 2026 Sebastien Rousseau <sebastienrousseau@users.noreply.github.com>
# SPDX-License-Identifier: Apache-2.0 OR MIT
#
# The development container. The base is pinned by digest, which
# Dependabot keeps current; the compilers are the ones Cargo.toml and
# rust-toolchain.toml name; Node, for the Markdown lint, is the official
# build, checked against its published SHA-256.
FROM mcr.microsoft.com/devcontainers/rust:2.1-bookworm@sha256:99196945fec17043ebd2d802b01c9700a68e51722a009612fbc3ab31c1cf325d

ARG NODE_VERSION=22.24.0
RUN case "$(uname -m)" in \
    x86_64) arch=x64 sum=d97f6cf3dcda8aac8401ffc168b0e6b6debb387a10816752e40e4bc88de33fa2 ;; \
    aarch64) arch=arm64 sum=2c80687029b236cb3db838be270e061391b6cee0bf32ac9aa303a3f15c405152 ;; \
  esac \
  && curl -fsSLo /tmp/node.tar.xz "https://nodejs.org/dist/v$NODE_VERSION/node-v$NODE_VERSION-linux-$arch.tar.xz" \
  && echo "$sum  /tmp/node.tar.xz" | sha256sum --check --strict \
  && tar -xJf /tmp/node.tar.xz -C /usr/local --strip-components=1 \
  && rm /tmp/node.tar.xz

COPY Cargo.toml rust-toolchain.toml /tmp/pins/
USER vscode
RUN pinned="$(sed -n 's/^channel = "\(.*\)"/\1/p' /tmp/pins/rust-toolchain.toml)" \
  && msrv="$(sed -n 's/^rust-version = "\(.*\)"/\1/p' /tmp/pins/Cargo.toml)" \
  && rustup toolchain install "$pinned" --profile minimal \
    --component rustfmt,clippy,llvm-tools-preview \
  && rustup toolchain install "$msrv" --profile minimal \
  && rustup default "$pinned"
