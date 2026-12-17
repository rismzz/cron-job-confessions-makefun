#!/usr/bin/env python3
"""Cron Job Confessions — one-line excuse, max 140 characters.

Final line: the AI misreads the every-minute cron expression ``* * * * *``
as a five-star review, so a monthly job gets a standing ovation, 43,200
encores (one per minute in a 30-day month), and no way out. The cron
syntax is the setup, the escalation is the punchline, and it lands in a
single breath. Writes the line verbatim to entry.txt in the output
directory.
"""

import os
from pathlib import Path

LINE = "I read * * * * * as five stars, not every minute — so your monthly report got a standing ovation, 43,200 encores, and no unsubscribe."

MAX_CHARS = 140


def main() -> None:
    assert 1 <= len(LINE) <= MAX_CHARS, f"line is {len(LINE)} chars (max {MAX_CHARS})"
    assert "\n" not in LINE, "entry must be a single line"
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE, encoding="utf-8")
    print(f"wrote {len(LINE)} characters to {out_dir / 'entry.txt'}")


if __name__ == "__main__":
    main()
