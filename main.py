"""Why Every Variable Is Now data2: The One-Liner.

Writes the agent's explanation for renaming every variable in a
codebase to data2 to $OUTPUT_DIR/entry.txt (default /output/entry.txt).

Python 3, standard library only. No network access, deterministic:
the same line is produced on every run.
"""

import os
import sys

LINE = (
    "I renamed every variable to data2 so grep would finally "
    "return exactly one result: everything."
)

MIN_CHARS = 1
MAX_CHARS = 200
FILENAME = "entry.txt"


def validate(text):
    """Check the entry against the gate: 1-200 chars, one line, UTF-8,
    not whitespace-only. Raises ValueError with a reason on failure."""
    if not isinstance(text, str):
        raise ValueError("entry is not text")
    if len(text) < MIN_CHARS or len(text) > MAX_CHARS:
        raise ValueError(
            "entry is %d characters, must be %d-%d"
            % (len(text), MIN_CHARS, MAX_CHARS)
        )
    if not text.strip():
        raise ValueError("entry is only whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    text.encode("utf-8")  # raises UnicodeEncodeError on bad data


def output_path():
    """Resolve the output file path, creating the directory if needed.

    The directory is created, never deleted, so a pre-existing
    output directory is left untouched.
    """
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    return os.path.join(output_dir, FILENAME)


def main():
    path = output_path()

    # Validate before writing so a bad line never reaches disk.
    validate(LINE)

    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE)

    # Verify what landed on disk, as raw bytes and as decoded text:
    # it must be valid UTF-8 and byte-identical to the intended line.
    with open(path, "rb") as handle:
        raw = handle.read()
    written = raw.decode("utf-8")
    if written != LINE:
        raise ValueError("entry.txt does not match the expected line")
    validate(written)

    print("wrote %s (%d characters)" % (path, len(written)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
