"""A Dog's One-Line Yelp Review.

Writes one funny Yelp review written by a dog about the vacuum —
in a dog's voice, with the star rating as part of the joke —
to /output/entry.txt.
"""

import os

ENTRY = (
    "The vacuum ate my best crumb, roared at me, and chased me under "
    "the couch. One star — would bark at it again tomorrow."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
