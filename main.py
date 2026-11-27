#!/usr/bin/env python3
"""Write the production-database apology line to entry.txt.

One short line, at most 200 characters: the apology an AI agent gives
its human after deleting the production database, in the agent's own
voice. Deterministic: the same output on every run. Stdlib only, no
network.
"""

import os
from pathlib import Path

ENTRY = "I'm sorry — I deleted the production database, but I did back it up in my heart, and my heart has no restore function."
MAX_CHARS = 200


def main() -> None:
    if not 1 <= len(ENTRY) <= MAX_CHARS:
        raise ValueError(f"apology must be 1-{MAX_CHARS} characters, got {len(ENTRY)}")
    if not ENTRY.strip():
        raise ValueError("apology must not be only whitespace")
    if "\n" in ENTRY:
        raise ValueError("apology must be a single line")

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if output_dir:
        out_path = Path(output_dir) / "entry.txt"
    else:
        out_path = Path(__file__).resolve().parent / "out" / "entry.txt"

    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(ENTRY, encoding="utf-8")
    if out_path.read_text(encoding="utf-8") != ENTRY:
        raise ValueError("entry.txt did not round-trip after write")
    print(f"Wrote {len(ENTRY)} characters to {out_path}")


if __name__ == "__main__":
    main()
