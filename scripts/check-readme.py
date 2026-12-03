#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 Sebastien Rousseau <sebastienrousseau@users.noreply.github.com>
# SPDX-License-Identifier: Apache-2.0 OR MIT
"""Fail if README.md drifts from the portfolio README template.

The template (README-TEMPLATE.md in sebastienrousseau/standards) fixes
the level-2 headings and their order, so a reader finds Install,
Security or Stability guarantees in the same place in every repository.
Nothing checked that, and every README in this family had drifted from
it by 0.0.16. This checks the three things the template makes a rule:

- the level-2 headings, exactly and in order;
- no `{{PLACEHOLDER}}` left outside code;
- the SPDX line, the centred title and the Scorecard badge.

The badge is the template's public `ossf-scorecard` one. From 0.0.18
the Scorecard workflow publishes its results, so the badge shows a real
score; `test-scorecard-policy.py` holds the workflow to the rules that
publishing depends on.
"""

import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
PROJECT = "xmlschema"

HEADINGS = [
    "Contents",
    "Install",
    "Requirements",
    "Quick Start",
    f"The {PROJECT} ecosystem",
    "Capabilities at a glance",
    "Ecosystem comparison",
    "Benchmarks",
    "Features",
    "Configuration",
    "Examples",
    f"When not to use {PROJECT}",
    "Development",
    "Security",
    "Documentation",
    "Stability guarantees",
    "License",
]

STRUCTURE = [
    "<!-- SPDX-License-Identifier:",
    f'<h1 align="center">{PROJECT}</h1>',
    f"img.shields.io/ossf-scorecard/github.com/sebastienrousseau/{PROJECT}?style=for-the-badge",
]

FENCED = re.compile(r"```.*?```", re.S)
INLINE = re.compile(r"`[^`\n]*`")
TOKEN = re.compile(r"\{\{[A-Z0-9_]+\}\}")


def problems(text: str) -> list[str]:
    """Every way `text` departs from the template; empty when it conforms."""
    found = []
    if not text.startswith("<!-- SPDX-License-Identifier:"):
        found.append("the first line is not the SPDX licence comment")
    found += [f"missing: {item}" for item in STRUCTURE if item not in text]
    prose = INLINE.sub("", FENCED.sub("", text))
    found += [f"unresolved placeholder: {t}" for t in sorted(set(TOKEN.findall(prose)))]
    actual = re.findall(r"(?m)^## (.+?)\s*$", FENCED.sub("", text))
    if actual != HEADINGS:
        found.append(
            "level-2 headings differ from the template\n"
            f"  expected: {HEADINGS}\n  found:    {actual}"
        )
    return found


def main() -> int:
    path = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / "README.md"
    found = problems(path.read_text(encoding="utf-8"))
    for item in found:
        print(f"{path.name}: {item}")
    if not found:
        print(f"{path.name}: follows the README template")
    return 1 if found else 0


if __name__ == "__main__":
    sys.exit(main())
