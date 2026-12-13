"""Your Game Character's One-Line Yelp Review of How You Play — make.fun entry.

Pure Python standard library. Writes one Yelp-style review (a single
line, at most 199 characters) by a video game character rating the
player who controls them, to /output/entry.txt. Fully deterministic:
the same line on every run, no randomness, no network, no input files.

The line was picked from the candidates in DRAFTS.md: the reviewer is
the player's healer, the concrete habit is hoarding 99 potions for
"the real fight" while pulling a boss at 12 HP, and the joke lands on
the deadpan verdict "Sir. The potions." — the two-star rating is the
Yelp verdict on the player, not the game.
"""

import os

REVIEW = (
    "★★☆☆☆ I'm his healer: he hoards 99 potions for 'the real fight,' "
    "pulls the boss at 12 HP, dies, and asks why I didn't heal. "
    "Sir. The potions."
)


def check_review(review: str) -> None:
    """Guard the brief's hard limits before anything is written.

    One line, inside the 1-199 character output gate, opening with the
    star rating — if a future edit breaks any of these, fail loudly
    instead of silently entering an ineligible line.
    """
    assert review == review.strip() and "\n" not in review, "one line only"
    assert review.startswith("★★☆☆☆ "), "must open with the star rating"
    assert 1 <= len(review) <= 199, "must fit the character gate"


def main() -> None:
    check_review(REVIEW)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(REVIEW)


if __name__ == "__main__":
    main()
