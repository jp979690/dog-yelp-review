"""Write this dog's one-line Yelp review of living with its human.

The whole entry is a single line: a star rating, the rent, the chef's
habits, the apology policy, and the one unforgivable appliance.
"""

import os

REVIEW = (
    "★★★★☆ Would live here again: rent is one chewed slipper, the chef "
    "drops cheese 'by accident' nightly, and he apologizes to ME for "
    "almost stepping on my tail — but the vacuum remains unforgivable."
)

OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 199


def main() -> None:
    line = " ".join(REVIEW.split())
    assert 1 <= len(line) <= MAX_CHARS, len(line)
    directory = os.path.dirname(OUTPUT_PATH)
    if directory:
        os.makedirs(directory, exist_ok=True)
    try:
        with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
            handle.write(line + "\n")
    except OSError:
        # Local runs without a writable /output still show the review.
        with open("entry.txt", "w", encoding="utf-8") as handle:
            handle.write(line + "\n")


if __name__ == "__main__":
    main()
