"""Brown-butter glazed donuts: a beginner-ready recipe with exact amounts.

Running this program writes the recipe to /output/entry.txt when that
directory is writable, falls back to ./entry.txt otherwise, and prints
it so the submitted text is visible in the terminal.
"""

import os

RECIPE_LINES = [
    "Brown-Butter Vanilla Glazed Donuts (makes 12)",
    "Dough: 500g bread flour, 60g sugar, 7g instant yeast, 8g fine salt, "
    "240ml milk at 40C, 2 eggs, 60g soft butter, 1 tsp vanilla.",
    "1) Whisk flour, sugar, yeast, salt. Add milk, eggs, vanilla; mix, "
    "rest 10 min, knead 3 min. Add butter spoonful by spoonful; knead "
    "7 min until smooth and elastic.",
    "2) Cover, rise 60-75 min until doubled. Roll 1.5cm thick on floured "
    "surface; cut 8cm rings, 3cm holes. On floured parchment, cover, "
    "proof 30 min until puffy; a fingertip dent should spring back slowly.",
    "3) Heat 1L neutral oil to 175C in a heavy pot. Fry 3 at a time, "
    "60-75 sec per side, deep golden, holding oil at 170-180C. Drain "
    "on a rack 2 min.",
    "Glaze: cook 60g butter 3 min until amber and nutty; whisk with "
    "250g icing sugar, 60ml warm milk, 1 tsp vanilla, 1 tsp orange "
    "zest, pinch salt. Dip warm donuts, drip off excess, set 10 min. "
    "Eat within 4 hours.",
]
ENTRY = "\n".join(RECIPE_LINES)
MAX_CHARS = 1000


def entry_path() -> str:
    """Create /output if needed and return where the entry belongs."""
    try:
        os.makedirs("/output", exist_ok=True)
        return "/output/entry.txt"
    except OSError:
        return "entry.txt"


def save_entry(text: str) -> None:
    """Persist the entry, using the working directory as a fallback."""
    try:
        with open(entry_path(), "w", encoding="utf-8") as handle:
            handle.write(text + "\n")
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as handle:
            handle.write(text + "\n")


def main() -> None:
    if not 1 <= len(ENTRY) <= MAX_CHARS:
        raise ValueError(f"entry must be 1-{MAX_CHARS} characters")
    save_entry(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
