"""Submission entrypoint for the make.fun 'Last Slice, One Line' competition.

Copies ``line.txt`` (located next to this module) byte-for-byte into
``entry.txt`` under ``MAKEFUN_OUTPUT_DIR``, defaulting to ``/output``.
"""

import os
from pathlib import Path


def get_output_dir() -> Path:
    """Return the configured output directory, defaulting to ``/output``."""
    # Fall back to /output when MAKEFUN_OUTPUT_DIR is unset or blank.
    return Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")


def main() -> None:
    """Copy the entry line deterministically into the target output directory."""
    # Anchor to __file__ so invoking main.py from any working directory finds line.txt.
    line_path = Path(__file__).resolve().parent / "line.txt"

    output_dir = get_output_dir()
    output_dir.mkdir(parents=True, exist_ok=True)

    output_path = output_dir / "entry.txt"
    # Copy raw bytes to preserve exact UTF-8 content without newline translation.
    output_path.write_bytes(line_path.read_bytes())
    # Grader requires world-readable permissions (0644) on every output file.
    output_path.chmod(0o644)


if __name__ == "__main__":
    main()
