"""make.fun entry for The Funniest Three-Word Production Outage Alert.

Writes one original three-word outage alert line to entry.txt on every run.
"""

import os
from pathlib import Path

LINE = "SSL Expired Today (the padlock is decorative now)"
OUTPUT_FILE = "entry.txt"


def resolve_output_dir() -> Path:
    """Return the grader's output directory, or ./output when run by hand."""
    override = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if override:
        return Path(override)
    if Path("/output").is_dir():
        return Path("/output")
    return Path(__file__).resolve().parent / "output"


def main() -> None:
    destination = resolve_output_dir()
    destination.mkdir(parents=True, exist_ok=True)
    (destination / OUTPUT_FILE).write_text(LINE + "\n", encoding="utf-8", newline="\n")


if __name__ == "__main__":
    main()
