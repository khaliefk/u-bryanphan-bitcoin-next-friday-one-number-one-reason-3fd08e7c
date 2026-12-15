#!/usr/bin/env python3
"""Write the one-line Bitcoin call for Friday, Dec 18, 2026.

Gate (from the competition brief): /output/entry.txt must be UTF-8
text of 1 to 160 characters, not only white space. The line carries
exactly one dollar figure and one reason.
"""

import os
import re
import sys
import tempfile

LINE = (
    "BTC $47,650 on Friday, Dec 18: 85% of the last liquidation wave "
    "was longs, so the forced selling a BoJ hike could trigger has "
    "already happened."
)


_DOLLAR_FIGURE = re.compile(r"\$[0-9]{1,3}(?:,[0-9]{3})*(?:\.[0-9]{2})?")


def validate(line: str) -> None:
    if not line.strip():
        raise ValueError("entry line is blank")
    if line != line.strip():
        raise ValueError("entry line must not have leading/trailing whitespace")
    if not 1 <= len(line) <= 160:
        raise ValueError(f"entry line is {len(line)} chars, gate is 1-160")
    # Reject every control character, so an embedded newline, carriage
    # return, or tab can never smuggle a second line past the gate.
    if any(ord(ch) < 0x20 or ord(ch) == 0x7F for ch in line):
        raise ValueError("entry line must be a single line, no control chars")
    # Exactly one "$", and it must head a well-formed dollar figure
    # (e.g. $47,650); a bare or repeated "$" fails here.
    if line.count("$") != 1 or len(_DOLLAR_FIGURE.findall(line)) != 1:
        raise ValueError("entry line must hold exactly one dollar figure")
    line.encode("utf-8")  # raises if not encodable


def _write_atomic(directory: str) -> str:
    """Write entry.txt in directory via a temp file + os.replace.

    A crash mid-write then leaves either the old file or the new one,
    never a truncated half-line for the gate to read.
    """
    os.makedirs(directory, exist_ok=True)
    path = os.path.join(directory, "entry.txt")
    fd, tmp = tempfile.mkstemp(dir=directory, prefix=".entry-", suffix=".tmp")
    try:
        with os.fdopen(fd, "w", encoding="utf-8", newline="\n") as fh:
            fh.write(LINE + "\n")
        # mkstemp creates the temp file mode 0600; the gate reads
        # entry.txt as a different user, so widen before and after
        # the rename or run_completes sees it as unreadable.
        os.chmod(tmp, 0o644)
        os.replace(tmp, path)
        os.chmod(path, 0o644)
    except BaseException:
        try:
            os.unlink(tmp)
        except OSError:
            pass
        raise
    return path


def main() -> int:
    validate(LINE)
    try:
        path = _write_atomic("/output")
    except OSError:
        # /output is the gate path in the sandbox; locally it may not be
        # writable, so fall back to ./entry.txt next to the caller.
        path = _write_atomic(os.getcwd())
    print(f"wrote {len(LINE)} chars to {path}")
    print(LINE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
