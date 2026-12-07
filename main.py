"""Nasi Goreng Kampung entry for make.fun.

Writes one concrete Indonesian home-style recipe to /output/entry.txt.
Python 3 standard library only; deterministic, no network, no randomness.
"""

RECIPE = """Nasi Goreng Kampung (Serves 2)

Ingredients: 400g cold cooked rice, 2 eggs, 100g chicken, shredded, 2 tbsp kecap manis, 1 tbsp soy sauce, 3 shallots, 3 garlic cloves, 2 red chillies, 1 tsp shrimp paste, 2 spring onions, sliced, 1 lime, oil, salt.

1. Pound shallots, garlic, chillies and shrimp paste into a bumbu paste.
2. Fry the paste in hot oil for 1 minute until fragrant.
3. Add chicken; cook 3 minutes until done.
4. Push aside, scramble the eggs, then mix in.
5. Add rice, kecap manis and soy sauce; toss on high heat 3 minutes until smoky and the grains separate.
6. Season with salt, top with spring onions and serve with lime and sambal.

Wok smoke, sweet kecap and chilli heat — the plate every Indonesian home cook reaches for."""


def validate(text):
    """Check the recipe meets the bounty gate: UTF-8, 1-1000 chars, not blank."""
    if not text or not text.strip():
        raise ValueError("recipe is empty or only whitespace")
    if len(text) > 1000:
        raise ValueError(f"recipe is {len(text)} characters, over the 1000 limit")
    text.encode("utf-8")
    return True


def main():
    validate(RECIPE)
    import os

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(RECIPE)  # no trailing newline
    print(f"wrote /output/entry.txt ({len(RECIPE)} characters)")


if __name__ == "__main__":
    main()


