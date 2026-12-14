"""Taste of Home: one line, one trick.

Grandma's tomato egg noodles, and the single trick is frying the tomato
paste in oil until it turns brick-red and sweet before the noodle water
goes in. The colour change is the specific, doable detail; the splash
of starchy water is what makes it taste like her kitchen, not a recipe.
"""

import os

LINE = (
    "Grandma's tomato egg noodles: fry the tomato paste in oil until "
    "it turns brick-red and sweet, then splash in the noodle water — "
    "that's the taste of her kitchen."
)


def write_entry(text: str) -> str:
    """Write the entry text where the grader reads it."""
    out_dir = "/output" if os.path.isdir("/output") else "output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(text + "\n")
    return path


if __name__ == "__main__":
    assert 1 <= len(LINE) <= 200, len(LINE)
    print(write_entry(LINE))
    print(LINE)
