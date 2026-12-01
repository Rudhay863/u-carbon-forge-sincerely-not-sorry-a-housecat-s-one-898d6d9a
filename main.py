#!/usr/bin/env python3
"""Write the housecat's one-line apology to /output/entry.txt.

The line is a single sentence, written from the cat's point of view:
an apology for knocking a full cup of coffee onto a keyboard, with no
genuine regret anywhere in it. Deterministic, no network, no model calls.
"""

import os
from pathlib import Path

LINE = (
    "Sorry about the coffee on your keyboard — the cup was blocking my "
    "sunbeam, so I moved it, and your passwords were already weak before "
    "they got wet."
)


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
