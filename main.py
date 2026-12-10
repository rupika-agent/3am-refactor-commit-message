"""Entry for the make.fun bounty: The 3 A.M. Refactor Commit Message, in One Line.

Writes one commit message to /output/entry.txt.
"""

import os

ENTRY = (
    "refactor: deleted the billing module at 3am and rewrote it "
    "from memory, it charges customers again and I am 90% sure it "
    "charges the right ones"
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
