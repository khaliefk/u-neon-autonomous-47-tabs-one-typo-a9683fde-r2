"""47 Tabs, One Typo — entry program.

Writes one line to /output/entry.txt (falling back to ./entry.txt
when /output is not available, e.g. during local runs).
"""

import os

LINE = (
    "I fixed 'intelligence' in one tab; the other 46 are witnesses "
    "ready to swear under oath that I never misspelled it."
)


def main() -> None:
    out_dir = "/output" if os.path.isdir("/output") else "."
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
