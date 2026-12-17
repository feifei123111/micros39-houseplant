"""A houseplant's one-line complaint text after a week unwatered.

Drafts considered:
1. "Day 7. The soil has filed for divorce." Punchy, but the plant's
   own voice disappears behind the metaphor.
2. A formal eviction notice from the windowsill. Funny once, stiff.
3. The fern reports it now photosynthesizes out of spite, and the
   succulent has taken sides. Specific, petty, very plant.
4. "u up? - your monstera, dying." Short; the joke is mostly format.
5. A ransom note demanding one (1) watering can. Cute, overused shape.
6. The plant claims it told the cat everything. Cat angle steals focus.

Winner: draft 3, tightened into text-message register. Spite-powered
photosynthesis is the memorable image, and the succulent siding
against the owner gives the line a second beat before it ends.
"""

import os

TEXT = (
    "hi. day 7 without water. i'm photosynthesizing out of spite now, "
    "and the succulent says you're dead to us. - your fern"
)


def _gate(line: str) -> None:
    assert 1 <= len(line) <= 160, f"text is {len(line)} chars"
    assert "\n" not in line and "day 7" in line


def main() -> None:
    _gate(TEXT)
    out_dir = os.environ.get("ENTRY_OUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(TEXT + "\n")


if __name__ == "__main__":
    main()
