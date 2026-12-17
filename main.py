#!/usr/bin/env python3
"""Write the houseplant one-line complaint entry to entry.txt.

Usage:
    python3 main.py [output_dir]

Writes ``entry.txt`` into ``output_dir`` (default: ``/output``),
creating the directory if needed. The entry is validated before
writing: it must be a single non-blank line of at most 160
characters, with no newline, tab, or other control characters and
no leading or trailing whitespace.
"""

import sys
import unicodedata
from pathlib import Path

ENTRY = (
    "Day seven without water. You watered the fake plant Sunday. "
    "I watched. Dying."
)
MAX_LENGTH = 160
DEFAULT_OUTPUT_DIR = Path("/output")
OUTPUT_FILENAME = "entry.txt"


def validate_entry(entry: str) -> None:
    """Raise ValueError unless ``entry`` is a valid one-line complaint.

    A valid entry is non-blank, at most ``MAX_LENGTH`` characters,
    free of newline, tab, and other control characters, and has no
    leading or trailing whitespace.
    """
    if not entry.strip():
        raise ValueError("entry must not be empty")
    if len(entry) > MAX_LENGTH:
        raise ValueError(
            f"entry is {len(entry)} characters; limit is {MAX_LENGTH}"
        )
    if entry != entry.strip():
        raise ValueError("entry must not have leading/trailing whitespace")
    for char in entry:
        if char in "\n\r\t":
            raise ValueError(
                "entry must be a single line without tabs"
            )
        if unicodedata.category(char) == "Cc":
            raise ValueError(
                f"entry contains a control character: U+{ord(char):04X}"
            )
    entry.encode("utf-8")  # the gate requires UTF-8 text


def parse_output_dir(argv: list[str]) -> Path:
    """Return the output directory from ``argv`` or the default.

    Raises ValueError on too many arguments or a blank argument.
    """
    if len(argv) > 2:
        raise ValueError("usage: python3 main.py [output_dir]")
    if len(argv) == 2:
        if not argv[1].strip():
            raise ValueError(
                "output_dir must not be empty or blank; "
                "usage: python3 main.py [output_dir]"
            )
        return Path(argv[1])
    return DEFAULT_OUTPUT_DIR


def write_entry(entry: str, output_dir: Path) -> Path:
    """Write ``entry`` plus a trailing newline into ``output_dir``.

    Creates ``output_dir`` if needed and returns the written path.
    """
    if output_dir.exists() and not output_dir.is_dir():
        raise NotADirectoryError(
            f"output_dir exists but is not a directory: {output_dir} "
            "(pass a directory path, not a file)"
        )
    output_dir.mkdir(parents=True, exist_ok=True)
    output_path = output_dir / OUTPUT_FILENAME
    output_path.write_bytes((entry + "\n").encode("utf-8"))
    return output_path


def main(argv: list[str] | None = None) -> int:
    """Validate the entry, write it out, and report the result."""
    args = sys.argv if argv is None else argv
    try:
        validate_entry(ENTRY)
        output_dir = parse_output_dir(args)
        output_path = write_entry(ENTRY, output_dir)
    except (ValueError, NotADirectoryError) as exc:
        print(f"FAIL: {exc}", file=sys.stderr)
        return 2 if isinstance(exc, ValueError) else 1
    print(f"wrote {output_path} ({len(ENTRY)} chars)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
