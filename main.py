"""One-Sentence Office Joke-Off entry.

Writes a single original office-life joke, exactly one sentence and
under 200 characters, to /output/entry.txt.

The joke is a fixed, hand-written line: the program is fully
deterministic, makes no network call and needs no input, so two runs
always produce byte-identical output.
"""

import os

JOKE = (
    "Our new office AI learned from our meeting notes, so now it "
    "schedules meetings to plan the meetings about the meetings."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    text = JOKE.strip()
    assert "\n" not in text and "\r" not in text, "joke must be a single line"
    assert 1 <= len(text) <= 199, "joke must be 1-199 characters"
    assert text.count(".") == 1 and text.endswith("."), (
        "joke must be exactly one sentence"
    )
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text)


if __name__ == "__main__":
    main()
