#!/usr/bin/env python3
"""Keep the spec and plan formats identical in pragmatic-skills and dark-factory.

pragmatic-skills writes specs and plans; the dark-factory plugin reads them. Each repo
ships its own copy of the two format files, so they can't drift without one side
misreading the other.

    scripts/check-formats.py <path to a dark-factory checkout>

Exit 1 if a copy differs. A dark-factory checkout without the files (an older
version) is reported and skipped, not failed.
"""

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PAIRS = [
    ("skills/write-spec/spec-format.md", "skills/orchestrator/templates/spec-format.md"),
    ("skills/write-plan/plan-format.md", "skills/orchestrator/templates/plan-format.md"),
]


def main():
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    other = Path(sys.argv[1]).resolve()
    drifted = []
    for ours, theirs in PAIRS:
        a, b = ROOT / ours, other / theirs
        if not b.exists():
            print(f"skip: {theirs} not in {other}")
            continue
        if a.read_text(encoding="utf-8") != b.read_text(encoding="utf-8"):
            drifted.append(f"{ours} differs from dark-factory/{theirs}")
    if drifted:
        print("\n".join(drifted))
        print("\nUpdate both copies (and bump the format version when the shape changes).")
        sys.exit(1)
    print("formats in sync")


if __name__ == "__main__":
    main()
