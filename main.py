#!/usr/bin/env python3
"""The unsent reply, filed where it belongs: in the ticket system.

A single line to a boss who treated 2:17 a.m. on a Saturday as office
hours. The joke lands in the paperwork — the resignation gets the same
triage label as every other weekend interruption: won't fix, duplicate.
"""

import os
from pathlib import Path

# One line, addressed to the boss, never to be sent. 195 characters.
LINE = (
    "At 2:17 a.m. Saturday, your 'quick question?' found me outside "
    "Dad's ER while Marcus covered my shift, so here's my answer: "
    "mark my resignation won't fix — duplicate of every weekend since March."
)


def main() -> None:
    """Write the line to entry.txt and verify it reads back intact."""
    assert len(LINE) <= 200, f"line is {len(LINE)} characters, over the 200 limit"
    assert "\n" not in LINE, "the unsent line must stay one line"

    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)

    entry_path = output_dir / "entry.txt"
    entry_path.write_text(LINE + "\n", encoding="utf-8")
    os.chmod(entry_path, 0o644)

    # Read it back: the unsent message should at least arrive on disk.
    assert entry_path.read_text(encoding="utf-8") == LINE + "\n"

    print(LINE)


if __name__ == "__main__":
    main()
