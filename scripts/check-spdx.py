#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 Sebastien Rousseau <sebastienrousseau@users.noreply.github.com>
# SPDX-License-Identifier: Apache-2.0 OR MIT
"""Every tracked source file declares its licence, and every licence
declared has its text in LICENSES/.

An in-house stand-in for `reuse lint` (the REUSE tool is a new
dependency, AGENTS.md 11): it checks the part Scorecard and downstream
packagers read, the SPDX header in the first lines of each Rust,
Python and shell file, and that LICENSES/<id>.txt exists for each id.
"""

import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
HEADER_LINES = 5
IDENT = re.compile(r"SPDX-License-Identifier:\s*([^*\n>]+?)\s*(?:-->|\*/)?\s*$", re.M)


def tracked(*patterns: str) -> list[str]:
    out = subprocess.run(
        ["git", "ls-files", "--", *patterns],
        cwd=ROOT, check=True, capture_output=True, text=True,
    ).stdout
    return [f for f in out.splitlines() if (ROOT / f).is_file()]


def main() -> int:
    missing, used = [], set()
    for name in tracked("*.rs", "*.py", "*.sh"):
        head = "\n".join((ROOT / name).read_text(errors="replace").splitlines()[:HEADER_LINES])
        found = IDENT.search(head)
        if not found:
            missing.append(name)
            continue
        expr = found.group(1).strip().strip('"')
        used.update(t for t in re.split(r"\s+(?:OR|AND|WITH)\s+|[()]", expr) if t.strip())
    texts = {p.stem for p in (ROOT / "LICENSES").glob("*.txt")}
    absent = sorted(used - texts)
    for name in missing:
        print(f"::error file={name}::no SPDX-License-Identifier in the first {HEADER_LINES} lines")
    for ident in absent:
        print(f"::error::LICENSES/{ident}.txt is missing; files declare {ident}")
    if missing or absent:
        return 1
    print(f"spdx ok: {len(tracked('*.rs', '*.py', '*.sh'))} files, licences {', '.join(sorted(used))}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
