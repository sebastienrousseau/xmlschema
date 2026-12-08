<!-- SPDX-FileCopyrightText: 2026 Sebastien Rousseau <sebastienrousseau@users.noreply.github.com> -->
<!-- SPDX-License-Identifier: Apache-2.0 OR MIT -->

# AGENTS.md

Invariants for changes to `xmlschema` (xML Schema (XSD) validation for Rust, with zero unsafe code), by
people or by automated agents. They are addressed to agents because an
agent can change many files before anyone looks.

## 1. Core invariants

1. **Input is hostile.** Everything parsed goes through oxml under its
   `Limits`; a new code path that reads input must keep a bound on what
   the input can make it spend.
2. **No unsafe code.** The crate is `#![forbid(unsafe_code)]`.
3. **Lockstep versions.** Versions move in `0.0.1` steps, only on the
   release branch `feat/v<next>`, and the whole oxml suite ships at one
   version, pinning its siblings at `=<version>`.
4. **Dual licence.** Apache-2.0 OR MIT; every source file carries an
   SPDX header (`scripts/check-spdx.py`).

## 2. Before you say it is done

```console
bash scripts/gate.sh
```

It must end with `all green`. A fix for a bug comes with a test that
failed before the fix; a fuzz finding comes with its input in
`fuzz/seeds/<target>/`. Function complexity stays under the ceilings
(cyclomatic 10, cognitive 15, Halstead difficulty 30, 60 lines), and a
function already listed in `complexity-baseline.tsv` may not get worse.
