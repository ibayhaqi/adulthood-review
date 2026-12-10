#!/usr/bin/env python3
"""The Funniest One-Line Review of Adulthood.

Writes one funny single-sentence review of adulthood to the output file.
Default output path: /output/entry.txt
Override with argv[1] or the ENTRY_OUTPUT environment variable (for local tests).
"""

import os
import sys
from pathlib import Path

REVIEW = (
    "Adulthood is performing your car's mystery rattle for a mechanic, "
    "sound effects and all, then watching the car behave perfectly "
    "the moment he listens."
)


def main() -> int:
    if len(sys.argv) > 1:
        out_path = Path(sys.argv[1])
    else:
        out_path = Path(os.environ.get("ENTRY_OUTPUT", "/output/entry.txt"))

    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(REVIEW, encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
