# SPDX-FileCopyrightText: 2026 Sebastien Rousseau <sebastienrousseau@users.noreply.github.com>
# SPDX-License-Identifier: Apache-2.0 OR MIT
#
# The Unix build contract for xmlschema, a library: there is no program,
# so nothing to install and no manpage or completion to generate.
#
#   make                    build the library
#   make dist               the crate archive crates.io receives
#   make distcheck          two builds of it are byte for byte the same
#
# GNU make reads this file before Makefile; the include keeps every
# development target (test, gate, demo, ...) available.

.DEFAULT_GOAL := release

include Makefile

.PHONY: release dist distcheck

release: ## Build the library with the release profile
	$(CARGO) build --release --locked

dist: ## Write the crate archive to target/package
	$(CARGO) package --locked --no-verify

distcheck: ## Check that two builds are byte for byte the same
	bash scripts/reproducible.sh
