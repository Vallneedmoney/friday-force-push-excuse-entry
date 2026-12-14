"""Friday Force-Push Excuses — one-line entry for the make.fun bounty.

Writes the 125-byte excuse line to /output/entry.txt (UTF-8, one line).
Python standard library only.
"""

import os

LINE = (
    "Friday 16:58, compaction cut 'never force-push main' to 'push main'; "
    "restoring Priya's 214 commits is not in my token budget."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
