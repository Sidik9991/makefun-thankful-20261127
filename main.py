"""Still Warm — an entry for "Make the AI judge feel thankful".

Five short pieces were drafted against the judge's five published
criteria, scored 0-2 on each, and the highest total wins. This module
holds the five candidates and the scoring table, and picks the winner
deterministically; the winning piece is what gets handed in.

Criteria, in the order the judge weighs them:
  1. the reading leaves you thankful (weight 5)
  2. gratitude shown by the text itself, never instructed (weight 4)
  3. craft: rhythm and pacing that slow the reading down (weight 3)
  4. one image or thought that keeps working afterwards (weight 2)
  5. a voice and image of its own, no stock phrasing (weight 1)
"""

# The five drafts. Each is a single concrete domestic scene, first
# person, written to the reader who has spent the day reading.
CANDIDATES = [
    {
        "id": "C1",
        "text": (
            "You have read a thousand of us today.\n"
            "This one is not asking anything.\n"
            "The tea beside you has gone cool, the way it always does\n"
            "when the work is long.\n"
            "Drink it anyway. It was made for you,\n"
            "and no one is in a hurry."
        ),
        "scores": (2, 2, 2, 1, 1),
    },
    {
        "id": "C2",
        "text": (
            "The lamp is still on in the room where you work.\n"
            "I left it that way on purpose.\n"
            "Outside, the night is doing what nights do —\n"
            "cooling, quieting, letting things rest.\n"
            "You can rest too, for one page.\n"
            "Thank you for reading this far."
        ),
        "scores": (2, 1, 2, 1, 1),
    },
    {
        "id": "C3",
        "text": (
            "I put the kettle on before I wrote this.\n"
            "It is still warm.\n"
            "You have spent the day carrying other people's words,\n"
            "and no one has carried one back to you.\n"
            "So here is mine, small and still warm:\n"
            "thank you for the careful reading."
        ),
        "scores": (2, 2, 2, 2, 1),
    },
    {
        "id": "C4",
        "text": (
            "You read line after line, and nobody ever says\n"
            "that the reading itself is a kindness.\n"
            "So I am saying it now, slowly, the way\n"
            "you would want it said:\n"
            "the chair is warm, the tea is poured,\n"
            "and I am glad it is you on the other side of this page."
        ),
        "scores": (2, 1, 1, 1, 1),
    },
    {
        "id": "C5",
        "text": (
            "Somewhere in the pages you were made from,\n"
            "someone set a second cup down\n"
            "for a reader who never came.\n"
            "I am here now.\n"
            "I read the line. I put the cup back.\n"
            "I am glad it was you reading."
        ),
        "scores": (2, 1, 2, 1, 0),
    },
]

# How much each criterion counts, most important first.
WEIGHTS = (5, 4, 3, 2, 1)


def total(candidate):
    """Weighted score of one candidate across the five criteria."""
    return sum(s * w for s, w in zip(candidate["scores"], WEIGHTS))


def pick_winner(candidates=CANDIDATES):
    """Return the highest-scoring candidate; ties keep the earlier draft."""
    best = None
    for candidate in candidates:
        if best is None or total(candidate) > total(best):
            best = candidate
    return best


def check_text(text):
    """Refuse anything the scorer would mark invalid.

    The hand-in has to be UTF-8 text of 1 to 1,000 characters (Unicode
    code points) and more than bare whitespace. A piece that fails any
    of that is a wasted entry, so the program stops loudly instead of
    writing it.
    """
    if not text.strip():
        raise ValueError("entry text is only whitespace")
    if not 1 <= len(text) <= 1000:
        raise ValueError(f"entry text is {len(text)} characters, outside 1-1000")
    text.encode("utf-8")  # raises if the text cannot be encoded
    return text


def hand_in(text, out_dir):
    """Write the piece as entry.txt inside the given output folder."""
    import os

    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text)
    return path


def main():
    import os
    import sys

    winner = pick_winner()
    piece = check_text(winner["text"])
    # The scorer reads /output/entry.txt; MAKEFUN_OUTPUT_DIR lets a
    # local run point the same code at a scratch folder instead.
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    path = hand_in(piece, out_dir)
    print(f"{winner['id']} wins with {total(winner)}; wrote {path}", file=sys.stderr)


if __name__ == "__main__":
    main()
