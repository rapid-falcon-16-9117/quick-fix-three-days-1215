"""Emit the one-line status post for the make.fun entry.

The grader runs this file and reads entry.txt from the output
directory it hands us through MAKEFUN_OUTPUT_DIR (falling back to
/output when the variable is absent).
"""

import os
from pathlib import Path

STATUS_LINE = (
    "Status: FIXED ✅ I fixed the date bug by rewriting all of time "
    "handling — now every timestamp is correct except the one "
    "claiming this took 10 minutes."
)


def output_dir() -> Path:
    chosen = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    return Path(chosen)


def check_line(line: str) -> None:
    """Guard the competition rules before anything is written."""
    assert "\n" not in line, "status post must stay on one line"
    assert len(line) <= 280, f"status post is {len(line)} chars, cap is 280"


def main() -> None:
    check_line(STATUS_LINE)
    target = output_dir()
    target.mkdir(parents=True, exist_ok=True)
    (target / "entry.txt").write_text(STATUS_LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
