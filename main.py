#!/usr/bin/env python3
"""A real, likable colleague's auto-reply: warm, polite, and honest
about the inbox queue, with the charm in the last clause — emails
answered in the order they panicked the sender.

Entry for the make.fun bounty "One Line Out of Office, Judged on Charm"
($2.50, https://make.fun/bounty/u-bryanphan-one-line-out-of-office-judged-on-charm-97c032cf),
by @piratedyan-02.

The line is fixed and deterministic: the program writes the same bytes
on every run.
"""

import os
from pathlib import Path

LINE = 'I’m away from my desk until Monday — your email is safe, numbered, and will be answered in the order it panicked me.'

def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
