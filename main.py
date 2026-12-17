#!/usr/bin/env python3
"""Write the Midnight Pantry Rescue Recipe Cards entry to /output/entry.txt."""

import os
from pathlib import Path

ENTRY = """MIDNIGHT GARLIC BUTTER PASTA (serves 1)
Ingredients:
- 100 g dried spaghetti
- 30 g butter (2 tablespoons)
- 3 garlic cloves, thinly sliced
- 1/4 teaspoon red pepper flakes
- 25 g grated parmesan (1/4 cup)
- 1 tablespoon olive oil
- 1/2 cup reserved pasta water
- Salt

Method:
1. Boil salted water and cook the spaghetti 1 minute short of package time.
2. Reserve 1/2 cup pasta water, then drain.
3. Heat the olive oil and butter in a wide pan over medium heat.
4. Add the garlic and pepper flakes. Cook 1 to 2 minutes until golden, not brown.
5. Add the drained pasta and 1/4 cup pasta water. Toss for 1 minute until the sauce clings.
6. Remove from heat, add the parmesan, and toss until creamy. Add more water a splash at a time if dry.

Pro tip: Starchy pasta water is the sauce. Add it before the cheese, so the cheese melts smoothly instead of clumping."""

OUTPUT_PATH = Path("/output/entry.txt")


def validate(text: str) -> None:
    if not 1 <= len(text) <= 1000:
        raise ValueError(f"entry must be 1-1000 characters, got {len(text)}")
    if not 600 <= len(text) <= 950:
        raise ValueError(f"recipe card must be 600-950 characters, got {len(text)}")
    if "\r" in text:
        raise ValueError("entry must use LF line endings only")
    if text != text.strip():
        raise ValueError("entry must not have leading or trailing whitespace")


def main() -> None:
    validate(ENTRY)
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(ENTRY + "\n", encoding="utf-8", newline="\n")
    os.chmod(OUTPUT_PATH, 0o644)


if __name__ == "__main__":
    main()
