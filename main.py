"""Late Again: The One-Line Excuse Contest — make.fun entry.

Prints the one-line entry exactly as confirmed. When MAKEFUN_OUTPUT_DIR
is set, also writes the same line to entry.txt in that directory.
"""

import os
from pathlib import Path

ENTRY = (
    "I'm not late — my calendar and the universe are running two "
    "different time zones today."
)


def save_entry() -> None:
    """Write ENTRY plus a newline to entry.txt when an output dir is set."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if out_dir:
        Path(out_dir).mkdir(parents=True, exist_ok=True)
        (Path(out_dir) / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


def main() -> None:
    # Print the confirmed excuse exactly, time zones included.
    print(ENTRY)
    save_entry()


if __name__ == "__main__":
    main()
