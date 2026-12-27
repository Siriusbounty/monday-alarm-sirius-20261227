"""Monday Ate My Alarm - one-line excuse entry.

The alarm does not wake the sleeper; it gets absorbed into the dream.
Inside the dream the ringing is a bomb timer, the snooze button is
the wire that must be cut, and saving the city costs the whole
morning. Heroism first, punctuality never.
"""

import os

LINE = (
    "Sorry, my alarm rang inside a dream where I was defusing a bomb, "
    "so I cut the snooze wire, saved the city, and woke up at 9:40."
)


def main() -> None:
    # Gate: exactly one non-empty line, at most 160 characters.
    assert 1 <= len(LINE) <= 160
    assert "\n" not in LINE and LINE.strip() == LINE
    output_path = "/output/entry.txt"
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    with open(output_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
