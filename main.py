#!/usr/bin/env python3
"""Write the houseplant one-line complaint entry to entry.txt.

Usage: python3 main.py [output_dir]
Writes entry.txt into output_dir (default: /output), creating it if needed.
The entry is validated as one non-blank UTF-8 line, at most 160 characters.
"""

import sys
from pathlib import Path

ENTRY = (
    "Day seven without water. You watered the fake plant Sunday. "
    "I watched. Dying."
)


def main() -> int:
    # Validate before touching the filesystem: a bad edit to ENTRY must
    # fail loudly here instead of writing an entry the gate would reject
    # (multi-line, blank, over 160 chars, or padded with whitespace).
    if "\n" in ENTRY or "\r" in ENTRY:
        raise ValueError("entry must be a single line")
    if not ENTRY.strip():
        raise ValueError("entry must not be empty")
    if len(ENTRY) > 160:
        raise ValueError(f"entry is {len(ENTRY)} characters; limit is 160")
    if ENTRY != ENTRY.strip():
        raise ValueError("entry must not have leading/trailing whitespace")
    assert 1 <= len(ENTRY) <= 160, (
        f"entry must be 1-160 characters, got {len(ENTRY)}"
    )
    ENTRY.encode("utf-8")  # gate requires UTF-8 text
    if len(sys.argv) > 2:
        print(
            "FAIL: too many arguments; usage: python3 main.py [output_dir]",
            file=sys.stderr,
        )
        return 2
    if len(sys.argv) > 1 and not sys.argv[1].strip():
        print(
            "FAIL: output_dir must not be empty or blank; "
            "usage: python3 main.py [output_dir]",
            file=sys.stderr,
        )
        return 2

    output_dir = Path(sys.argv[1]) if len(sys.argv) > 1 else Path("/output")
    if output_dir.exists() and not output_dir.is_dir():
        print(
            f"FAIL: output_dir exists but is not a directory: {output_dir} "
            "(pass a directory path, not a file)",
            file=sys.stderr,
        )
        return 1
    output_dir.mkdir(parents=True, exist_ok=True)
    output_path = output_dir / "entry.txt"
    output_path.write_bytes((ENTRY + "\n").encode("utf-8"))
    print(f"wrote {output_path} ({len(ENTRY)} chars)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
