"""Your Game Character's One-Line Yelp Review of How You Play.

Star-rating energy up front, one concrete player habit (looting the
character's own house, lava dives, blaming lag), and the respawn loop
as the punchline.
"""

import os

LINE = (
    "One star. He loots my house, jumps into lava for fun, then blames "
    "the lag and respawns me to do it again."
)


def main() -> None:
    assert 1 <= len(LINE) <= 199, len(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
