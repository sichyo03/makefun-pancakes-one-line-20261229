"""One-line pancake recipe entry.

The whole entry is a single cookable sentence: ratio, leavening with its
acid, a rest, pan heat, the bubble cue, and whipped whites for lift.
"""

import os

LINE = (
    "Whisk 2 cups flour, 2 tsp baking powder, ½ tsp soda; fold in "
    "1½ cups buttermilk, 2 yolks (4:3 ratio), rest 10 min, fold in "
    "2 soft-peak whites for lift, fry at 375°F, flip when bubbles "
    "pop and hold."
)


def main() -> None:
    # Gate: one line, 1-200 characters, written exactly as judged.
    assert 1 <= len(LINE) <= 200, len(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
