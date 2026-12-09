"""One-line entry for the make.fun bounty
"One Line, One Whole Story".

Writes a single one-line micro-story — a boy apprenticed at twelve
who hates his father's trade, a burial, and an ending in which his
hands remember what his heart never learned — to /output/entry.txt.

Deterministic, standard library only, no network access.
The entry line is 184 characters, within the 1-240 gate.
"""

import os

ENTRY = "I apprenticed to my father the cobbler at twelve and hated every stitch; the day I buried him, I opened his shop, sat at his bench, and my hands remembered what my heart never learned."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
