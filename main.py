"""Mom just learned to text entry.

Recipe: mom means to privately ask one kid if the other is
still mad, but sends it to the whole family group chat, in
all caps because she cannot find the shift key, then signs
it like a letter. The accidental audience is the joke: the
one person it was about reads it first, and mom's formal
sign-off makes the leak feel official and irreversible.
"""

import os

LINE = (
    "DONT TELL YOUR BROTHER IM ASKING BUT IS HE STILL MAD "
    "ABOUT THANKSGIVING. WHY IS HE REPLYING. LOVE, MOM"
)


def main() -> None:
    assert 1 <= len(LINE) <= 120, len(LINE)
    assert "\n" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
