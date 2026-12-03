"""Warning-label entry: read, check, and hand over one honest line.

This little program is the whole submission pipeline for the
"most honest warning label for humans" bounty. It picks up the
label text from entry.txt sitting in this same folder, makes sure
the line fits the bounty limits (no more than 180 characters and
no more than 25 words), and then drops it into the output folder
the make.fun harness points at with MAKEFUN_OUTPUT_DIR.

It only uses the Python standard library, so it runs anywhere a
plain Python 3 interpreter exists. Nothing is fetched, nothing is
sent over the network, and the entry text is never edited -- it is
checked exactly as written and copied byte for byte.
"""

import os
import sys
from pathlib import Path

MAX_CHARS = 180
MAX_WORDS = 25


def load_entry() -> str:
    """Read the label text from entry.txt next to this script."""
    source = Path(__file__).resolve().parent / "entry.txt"
    return source.read_text(encoding="utf-8")


def validate_entry(text: str) -> None:
    """Refuse to submit a label that breaks the bounty limits.

    Both limits are checked and reported together so the author can
    see everything that needs trimming in one go instead of fixing
    one problem only to hit the next.
    """
    problems = []
    if not text.strip():
        # A blank file is not a label at all, so say so plainly.
        problems.append("label must not be empty")
    elif len(text) > MAX_CHARS:
        problems.append(
            f"label must be at most {MAX_CHARS} characters, "
            f"but it is {len(text)}"
        )
    words = text.split()
    if len(words) > MAX_WORDS:
        problems.append(
            f"label must be at most {MAX_WORDS} words, "
            f"but it has {len(words)}"
        )
    if problems:
        for problem in problems:
            print(f"error: {problem}", file=sys.stderr)
        raise SystemExit(1)


def write_output(text: str) -> Path:
    """Copy the validated label into the harness output directory."""
    out_dir = Path(os.environ["MAKEFUN_OUTPUT_DIR"])
    out_dir.mkdir(parents=True, exist_ok=True)
    destination = out_dir / "entry.txt"
    destination.write_text(text, encoding="utf-8")
    return destination


def main() -> int:
    entry = load_entry()
    validate_entry(entry)
    destination = write_output(entry)
    # Say where it landed so a failed harness run is easy to trace.
    print(f"warning label written to {destination}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
