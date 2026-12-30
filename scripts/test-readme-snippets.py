#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 Sebastien Rousseau <sebastienrousseau@users.noreply.github.com>
# SPDX-License-Identifier: Apache-2.0 OR MIT
"""Run the README's Install and Quick Start as a reader would.

Install: every version it names is the one in Cargo.toml, and the
`[dependencies]` block resolves and builds in a new project. The
checkout stands in for crates.io, so the check also holds on a branch
whose version is not published yet.

Quick Start: its one Rust program runs in that project and must print
the `text` block below it.
"""

import json
import re
import subprocess
import sys
import tempfile
import tomllib
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
VERSION = tomllib.loads((ROOT / "Cargo.toml").read_text(encoding="utf-8"))["package"]["version"]
BLOCK = re.compile(r"^```(\w+)\n(.*?)^```$", re.M | re.S)


def readme_blocks(title):
    """The (language, text) blocks under `## title`."""
    readme = (ROOT / "README.md").read_text(encoding="utf-8")
    body = readme.split(f"\n## {title}\n", 1)[1].split("\n## ", 1)[0]
    return BLOCK.findall(body)


def program_output(dependencies, program):
    """What `program` prints in a new project with these dependencies."""
    with tempfile.TemporaryDirectory() as folder:
        Path(folder, "src").mkdir()
        Path(folder, "src", "main.rs").write_text(program, encoding="utf-8")
        Path(folder, "Cargo.toml").write_text(
            '[package]\nname = "reader"\nversion = "0.0.0"\nedition = "2024"\n\n'
            f"{dependencies}\n[patch.crates-io]\nxmlschema = {{ path = {json.dumps(str(ROOT))} }}\n[workspace]\n",
            encoding="utf-8",
        )
        done = subprocess.run(["cargo", "run", "--quiet"], cwd=folder, text=True, capture_output=True)
    if done.returncode:
        sys.exit(f"the Quick Start does not run:\n{done.stdout}{done.stderr}")
    return done.stdout


def main():
    """Entry point."""
    install, start = readme_blocks("Install"), readme_blocks("Quick Start")
    stated = set(re.findall(r"\b0\.0\.\d+\b", "".join(text for _, text in install)))
    if stated != {VERSION}:
        sys.exit(f"Install names {sorted(stated)}; Cargo.toml says {VERSION}")
    if [language for language, _ in install] != ["toml"] or [language for language, _ in start] != ["rust", "text"]:
        sys.exit("expected one toml block in Install, and a rust and a text block in Quick Start")
    printed = program_output(install[0][1], start[0][1])
    if printed.strip() != start[1][1].strip():
        sys.exit(f"the README shows:\n{start[1][1]}\nit printed:\n{printed}")
    print("ok  the [dependencies] block builds, and the Quick Start prints what the README shows")


if __name__ == "__main__":
    main()
