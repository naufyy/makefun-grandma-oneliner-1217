"""Entry for Grandma's Funniest One-Liner: one line to /output/entry.txt."""

import os

TEXT = (
    "I made soup. Not for you, for the freezer, but the freezer says "
    "you look thin, come Sunday and argue with the freezer."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
