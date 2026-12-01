"""One Funny Line entry: writes a single funny line to entry.txt.

Pure standard library. No network, no secrets, no dependencies.
"""

import os

LINE = (
    "This meeting could have been an email, so we scheduled three more "
    "meetings to figure out why it wasn't."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
