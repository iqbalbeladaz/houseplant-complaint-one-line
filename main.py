#!/usr/bin/env python3
"""The Houseplant's Complaint, One Line.

Entry for the make.fun bounty
u-anik-hasan-the-houseplant-s-complaint-one-line-de7541cb.

The program holds a shortlist of one-line texts a thirsty houseplant
sends its owner after a week without water, scores each one with a small
editorial rubric, and writes the best-scoring valid line (1-140
characters, a single line of at most 20 words, not only white space) to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt).

The rubric is deliberately simple and fully deterministic: every
candidate carries an editorial score assigned when it was written, and
the program only ever picks the highest-scoring candidate that passes
the gate. Two runs therefore write byte-identical output.

Python 3.13, standard library only, no network, no environment secrets.
"""

import os
import sys

MAX_CHARS = 140
MAX_WORDS = 20

# Each candidate: the text itself and an editorial score out of 10, judged
# on the bounty brief: reads as a text a houseplant sends its owner after
# a week without water, in the plant's own voice; makes the owner laugh
# out loud with a real twist; original angle, not a recycled plant joke;
# the plant's character comes through; lands as one tight line with its
# strongest word at the end.
CANDIDATES = [
    {
        "text": (
            "Day seven. I've started photosynthesizing resentment. Water "
            "me or I'm telling the succulents you have favourites."
        ),
        "score": 9.5,
        "note": (
            "Winner: plant voice, week marker, original science twist "
            "(\"photosynthesizing resentment\"), and a second punch with "
            "the succulents."
        ),
    },
    {
        "text": (
            "Day seven without water. I've started drinking my own "
            "condensation. This isn't a cry for help. It's an invoice."
        ),
        "score": 9.0,
        "note": "Clean deadpan closer (\"invoice\").",
    },
    {
        "text": (
            "Reminder: I'm a plant, not a cactus, and not a metaphor. "
            "Seven days, no water, and you're posting about self-care."
        ),
        "score": 8.5,
        "note": (
            "Very relatable modern punch; exactly 20 words, keep as-is."
        ),
    },
    {
        "text": (
            "Day seven. My leaves are crunchier than your excuses, and I "
            "heard you tell guests I'm 'low maintenance'."
        ),
        "score": 8.5,
        "note": (
            "Vivid opener; \"low maintenance\" is a familiar plant joke, "
            "hence lower."
        ),
    },
    {
        "text": (
            "Seven days, no water. I've started identifying as a raisin. "
            "Please send help, or at least a decent eulogy."
        ),
        "score": 8.0,
        "note": "Strong image (raisin); the eulogy closer is a touch soft.",
    },
    {
        "text": (
            "I have been dry for seven days and frankly, at this point, "
            "I'm just a salad waiting for a funeral."
        ),
        "score": 7.5,
        "note": "Dark and funny, but \"salad\" weakens the plant's own voice slightly.",
    },
]


def is_valid(text):
    """The bounty gate: 1-140 characters, one line, at most 20 words.

    Also rejects a line with a doubled space or a leading/trailing
    space: the text is what appears on the owner's phone, so every
    character on screen must earn its place.
    """
    if not isinstance(text, str):
        return False
    if not 1 <= len(text) <= MAX_CHARS:
        return False
    if not text.strip():
        return False
    if text != text.strip():
        return False
    if "  " in text:
        return False
    if "\n" in text or "\r" in text:
        return False
    if len(text.split()) > MAX_WORDS:
        return False
    return True


def pick_best(candidates):
    """Highest editorial score among gate-valid candidates.

    Ties break toward the shorter text, then toward the earlier entry in
    the list, so the choice is fully deterministic: the same shortlist
    always yields the same line, byte for byte.
    """
    valid = [c for c in candidates if is_valid(c["text"])]
    if not valid:
        raise ValueError("no candidate passes the 1-140 character, 20-word gate")
    valid.sort(key=lambda c: (-c["score"], len(c["text"])))
    return valid[0]


def main():
    chosen = pick_best(CANDIDATES)
    text = chosen["text"]

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="") as f:
        f.write(text)

    print(text)
    print(f"[{len(text)} characters, {len(text.encode('utf-8'))} bytes, "
          f"{len(text.split())} words, score {chosen['score']}/10 -> {out_path}]")
    return 0


if __name__ == "__main__":
    sys.exit(main())
