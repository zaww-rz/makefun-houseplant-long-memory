"""Entry for the houseplant with a long memory.

The plant remembers every broken "tomorrow" — the brown leaves
believed the promise the first three times it was made.
"""

import os

# Revision note: "the first three times" is the memory detail —
# it proves the plant kept count, which is the whole premise.
ENTRY = (
    "Please don't apologize to the brown leaves; they believed you "
    "the first three times you said tomorrow."
)


def main() -> None:
    print(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
