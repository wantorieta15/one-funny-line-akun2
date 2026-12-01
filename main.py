"""One Funny Line — entry writer (revised).

Rewritten from scratch by the reviser with a different structure from the
builder version: the line is assembled from ordered fragments, the output
location is resolved through a dedicated helper, and the file is written
with an explicit open/close pair instead of a context manager.

Pure Python standard library. No network access, no secrets, no third-party
dependencies. The entry text itself is unchanged.
"""

import os
import sys

OUTPUT_FILENAME = "entry.txt"
DEFAULT_OUTPUT_DIR = "/output"
OUTPUT_FILE_MODE = 0o644

# The entry line, kept as ordered fragments so the assembly step is explicit.
# Joined with single spaces, these reproduce the entry text exactly.
LINE_FRAGMENTS = (
    "This meeting could have been an email,",
    "so we scheduled three more meetings",
    "to figure out why it wasn't.",
)


def assemble_line(fragments=LINE_FRAGMENTS):
    """Join the fragments into the single entry line."""
    pieces = [fragment for fragment in fragments]
    return " ".join(pieces)


def resolve_output_dir(environ=os.environ):
    """Return the directory entry.txt goes to.

    Honors MAKEFUN_OUTPUT_DIR when set (and non-empty); otherwise falls back
    to the harness default.
    """
    configured = environ.get("MAKEFUN_OUTPUT_DIR")
    if configured:
        return configured
    return DEFAULT_OUTPUT_DIR


def write_entry(directory, text):
    """Write `text` to entry.txt inside `directory` and set its mode.

    Writes directly to the destination path (no temp file, no rename) and
    then applies an explicit 0o644 mode so the grader can read the file.
    Returns the full path of the written file.
    """
    os.makedirs(directory, exist_ok=True)
    target = os.path.join(directory, OUTPUT_FILENAME)
    handle = open(target, "w", encoding="utf-8")
    try:
        handle.write(text)
        handle.flush()
    finally:
        handle.close()
    os.chmod(target, OUTPUT_FILE_MODE)
    return target


def run():
    """Assemble the line and write it out. Returns a process exit code."""
    line = assemble_line()
    directory = resolve_output_dir()
    write_entry(directory, line)
    return 0


def main(argv=None):
    """Entry point kept thin: delegate everything to run()."""
    del argv  # no command-line arguments are used
    return run()


if __name__ == "__main__":
    sys.exit(main())
