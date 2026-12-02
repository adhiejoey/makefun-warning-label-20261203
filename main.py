"""Write the entry line to the output directory.

Reads entry.txt next to this script, validates the bounty gate
(UTF-8 text, one line, at most 25 words and 180 characters), and writes it byte-identical to $MAKEFUN_OUTPUT_DIR/entry.txt
(default /output). Uses only the Python standard library.
"""

import os
import sys
from pathlib import Path

MAX_WORDS = 25
MAX_CHARS = 180


def main() -> int:
    here = Path(__file__).resolve().parent
    source = here / "entry.txt"
    try:
        raw = source.read_bytes()
    except OSError as exc:
        print(f"error: cannot read {source}: {exc}", file=sys.stderr)
        return 1
    try:
        line = raw.decode("utf-8")
    except UnicodeDecodeError as exc:
        print(f"error: entry.txt is not valid UTF-8: {exc}", file=sys.stderr)
        return 1
    if not line.strip():
        print("error: entry is empty or only whitespace", file=sys.stderr)
        return 1
    if line != line.strip():
        print(
            "error: entry must not have leading or trailing whitespace",
            file=sys.stderr,
        )
        return 1
    if "\n" in line or "\r" in line:
        print("error: entry must be a single line", file=sys.stderr)
        return 1
    words = line.split()
    if len(words) > MAX_WORDS:
        print(
            f"error: entry is {len(words)} words, over the "
            f"{MAX_WORDS}-word limit",
            file=sys.stderr,
        )
        return 1
    if len(line) > MAX_CHARS:
        print(
            f"error: entry is {len(line)} characters, over the "
            f"{MAX_CHARS}-character limit",
            file=sys.stderr,
        )
        return 1
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    out_path = out_dir / "entry.txt"
    out_path.write_bytes(raw)
    if out_path.read_bytes() != raw:
        print("error: output does not match entry.txt", file=sys.stderr)
        return 1
    print(f"wrote {len(line)}-character entry to {out_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
