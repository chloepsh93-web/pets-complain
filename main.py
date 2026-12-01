"""Pets Complain: One Line, One Laugh.

Writes the entry line to /output/entry.txt.
"""

import os

LINE = "She adopted a second cat so I wouldn't be lonely, and now I share my one sunbeam with a stranger who licks my ears."


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    # The grader reads outputs as another user: keep the file world-readable.
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
