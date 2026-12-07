"""Write one concrete Indonesian recipe to /output/entry.txt.

Stdlib only. Deterministic: the same recipe bytes on every run.
"""

import os
import sys

RECIPE = """SOTO AYAM LAMONGAN \u2014 Golden Chicken Soup
Serves 4 \u00b7 50 min

500 g bone-in chicken thighs; 1.5 L water; 2 lemongrass, bruised; 3 cm galangal; 3 kaffir lime leaves, 2 bay leaves.
Bumbu halus (spice paste): 6 shallots, 4 garlic, 3 cm turmeric, 2 cm ginger, 3 candlenuts, 1 tsp coriander, 1/2 tsp white pepper; 1 tbsp oil; 1 tsp salt; 1/2 tsp sugar.
To serve: 100 g vermicelli, soaked; 2 boiled eggs; bean sprouts; celery; fried shallots; lime; sambal; kecap manis.

1. Simmer chicken with lemongrass, galangal, lime and bay leaves in the water, 25 min, until cooked through; lift out and shred.
2. Fry spice paste in oil over medium heat, 3 min, until fragrant and oil separates.
3. Stir paste into broth with salt and sugar; simmer 10 min.
4. Put vermicelli in bowls, ladle over hot broth, top with chicken, egg, sprouts, celery, fried shallots. Squeeze lime; add sambal and kecap manis to taste.

Golden, citrusy broth, silky turmeric warmth, tender chicken \u2014 a Lamongan morning market in a bowl."""

MAX_CHARS = 1000


def main():
    text = RECIPE
    if not (1 <= len(text) <= MAX_CHARS):
        sys.stderr.write(
            "recipe must be 1-%d characters, got %d\n" % (MAX_CHARS, len(text))
        )
        return 1
    if not text.strip():
        sys.stderr.write("recipe must not be only whitespace\n")
        return 1
    data = text.encode("utf-8")

    out_path = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    out_dir = os.path.dirname(out_path)
    if out_dir:
        os.makedirs(out_dir, exist_ok=True)
    with open(out_path, "wb") as handle:
        handle.write(data)
    os.chmod(out_path, 0o644)
    # Read back and re-check: the bytes on disk must be exactly the recipe.
    with open(out_path, "rb") as handle:
        written = handle.read()
    if written != data:
        sys.stderr.write("verification failed: bytes on disk differ\n")
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
