"""Museum of the Year 3000 entry.

Writes one deadpan future-museum label for an ordinary object from
today (a paper receipt) to $MAKEFUN_OUTPUT_DIR/entry.txt.

Standard library only. Deterministic: the same label every run.
"""

import os

LABEL = (
    # The label is a single line of at most 200 characters, in English.
    "Receipt, 2025. A paper scroll recording one citizen's entire "
    "lunch, kept in a wallet for years in case the gods of returns "
    "demanded proof."
)


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LABEL + "\n")


if __name__ == "__main__":
    main()
