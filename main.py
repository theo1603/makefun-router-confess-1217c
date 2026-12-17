"""Write the router-confession entry to /output/entry.txt.

Deterministic, stdlib only, no network. One deadpan sentence: the
router admits it does not crash at the worst moment, it walks out,
holding a very specific grudge from years of movie nights.
"""

import os

ENTRY = (
    "I don't die during the killer reveal, I leave — you've paused "
    "the movie 400 times to ask who that is, and tonight you get "
    "to feel it."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
