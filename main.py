"""Entry for the make.fun bounty: The 3 A.M. Refactor Commit Message, in One Line.

Writes one commit message to /output/entry.txt.
"""

import os

ENTRY = (
    "refactor: deleted the billing module at 3am and rewrote it "
    "from memory, it charges customers now and I am fairly confident it "
    "charges the right customers"
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
