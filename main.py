"""Write the group chat name entry to $MAKEFUN_OUTPUT_DIR/entry.txt.

Stdlib only. Deterministic: the same bytes on every run.
The name itself is a fixed string; no input is read and no randomness
is involved, so the grader sees identical output on every run.
"""

import os

ENTRY = "Seen, Graded, Ghosted"


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
