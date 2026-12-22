#!/usr/bin/env python3
"""One-line complaint from the Christmas tree.

Three weeks of service, a dry water bowl, and one act of quiet
revenge: shedding needles over the presents underneath.
"""

LINE = "Three weeks holding your crooked star, your blinking lights, and one chipped ornament nobody else would touch, and my water bowl's still dry — merry Christmas, I'm shedding on the presents."


def main() -> None:
    assert 1 <= len(LINE) <= 200
    assert "\n" not in LINE and "\r" not in LINE
    try:
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
