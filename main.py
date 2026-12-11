#!/usr/bin/env python3
"""Write the honest restart-popup line to /output/entry.txt."""

import os
from pathlib import Path

# Revised for specificity: the popup admits it waited for the worst
# moment (boss on the screen-share), names the exact unsaved file,
# and confesses the update's trivial payoff. The buttons tell the
# truth about the choice on offer.
LINE = (
    "Restart required to install updates: we waited until your boss "
    "joined the screen-share, 40 tabs unsaved, 'final_FINAL_v9.docx' "
    "open — all to add an AI button you'll never click. "
    "[Now] [Later (no)]"
)


def main() -> None:
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    # Clear only the contents, never the directory itself (it may be
    # mounted root-owned by the grader).
    for child in output_dir.iterdir():
        if child.is_file():
            child.unlink()
    assert 1 <= len(LINE) <= 199, len(LINE)
    assert LINE.strip()
    (output_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
