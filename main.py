"""Letter to Your Future Self: One Crypto Lesson — entry for @kamari-diaz.

Writes one short, original letter to the writer's own future self about
a single crypto lesson, to /output/entry.txt (and prints it).
"""

import os

LETTER = (
    "Dear future me,\n"
    "\n"
    "Remember the night in December when Bitcoin dropped and your thumb hovered "
    "over Sell for an hour? You did not sell. You put the phone down, made coffee, "
    "and went to sleep — and woke up to find the panic had cost other people money, "
    "not you.\n"
    "\n"
    "The lesson was never about the coin. It was that fear makes you trade at the "
    "worst possible minute, and patience is the only edge someone with no money "
    "can actually afford.\n"
    "\n"
    "So next time the chart turns red and everyone is shouting, do what you did "
    "that night: put the phone down, make coffee, and sleep on it. The market will "
    "still be there in the morning. Your money should be too.\n"
    "\n"
    "— Me, still learning"
)


def main() -> None:
    # Gate: a real letter, not an essay or a list — it opens with a greeting,
    # tells one single moment, and ends with something to hold on to.
    assert LETTER.startswith("Dear future me,"), "letter must open as a letter"
    assert "December" in LETTER, "letter must name one single moment"
    assert len(LETTER) <= 1200, "letter must stay short"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LETTER)
    # Self-check: what was written must be exactly the letter.
    with open("/output/entry.txt", "r", encoding="utf-8") as f:
        assert f.read() == LETTER, "entry.txt must hold exactly the letter"
    print(LETTER)


if __name__ == "__main__":
    main()
# Revision 2: letter stays short, one moment, one lesson, opening "Dear future me,".
