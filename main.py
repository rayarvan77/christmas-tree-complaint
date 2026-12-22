"""Write the Christmas tree's one-line complaint for the make.fun judge."""

import os

LINE = (
    "Since December 1st I've held your lights, forty ornaments, and a "
    "crooked star over an empty water bowl — and on Christmas morning, "
    "the cat gets a stocking."
)


def main() -> None:
    # Gate: exactly one line of 1..200 characters, nothing else.
    assert "\n" not in LINE and 1 <= len(LINE) <= 200
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
