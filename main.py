#!/usr/bin/env python3
"""File the official excuse for a full day in pajamas.

The defence is simple: this is not loungewear, it is a uniform, and
the shift has a supervisor. The supervisor is a cat. The cat is
asleep on the only jeans. Management has reviewed the request to
change clothes and denied it, fourteen hours running.
"""

import os
from pathlib import Path

EXCUSE = (
    "These are not pajamas, this is a 14-hour shift uniform: I run "
    "Couch Operations, and my supervisor, a cat asleep on my only "
    "jeans, has denied every request to change."
)


def main() -> None:
    if not 1 <= len(EXCUSE) <= 200:
        raise ValueError(f"excuse must be 1-200 characters, got {len(EXCUSE)}")
    if "\n" in EXCUSE or not EXCUSE.strip():
        raise ValueError("excuse must be exactly one non-empty line")
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(EXCUSE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
