#!/usr/bin/env python3
"""The Houseplant's Complaint, One Line -- make.fun bounty entry.

Writes one text message, as if a thirsty houseplant sent it to its
owner after a week without water, to /output/entry.txt (or
./output/entry.txt when run locally outside the grader sandbox).

The gate accepts UTF-8 text of 1 to 140 characters, not only white
space, and the brief caps the line at 20 words. The house judge
compares two lines at a time and weighs, most important first:
  1. it reads as a text a houseplant sends its owner after a week
     without water, in the plant's own voice
  2. it makes the owner laugh: a real twist or deadpan accusation,
     not a cute plea and not a pun everyone can see coming
  3. it is original: a fresh angle rather than a recycled plant joke
  4. the plant's character comes through: leaves, soil, light and
     thirst shape the complaint
  5. it lands as one tight line of at most 20 words, with its
     strongest word at the end

This program holds a shortlist of hand-written candidate lines,
scores each one against those five published criteria with a small
deterministic feature scorer, and writes the highest-scoring line.
Ties break toward the shorter line. The output is byte-identical on
every run: standard library only, no network, no randomness.
"""

import os
import sys

MAX_CHARS = 140
MAX_WORDS = 20

# Candidate lines, each hand-written for this bounty. Every line is a
# single text message in the plant's own voice after a week of
# neglect: the owner is the one being accused, and the plant's soil,
# leaves, roots or pot carry the complaint.
CANDIDATES = [
    "You walked past me twice today, coffee in hand. "
    "My soil is now legally a desert.",

    "You bought me a bigger pot last month. "
    "Bold of you to give the drought more room.",

    "Day seven. I have started rationing my own leaves, "
    "and the window is doing better than me.",

    "You talk to me for growth, then starve me for a week. "
    "Pick a management style.",

    "My soil cracked into a tiny desert. "
    "You walked past it twice, holding coffee.",

    "Seven days dry. My roots have seen things. "
    "Mostly your shoes, walking away.",
]

# Words from the plant's side of the neglect: soil, leaves, roots,
# the pot, and thirst itself. Criterion 4 rewards these.
PLANT_DETAIL_WORDS = (
    "soil", "leaves", "leaf", "roots", "root", "pot", "drought",
    "thirst", "thirsty", "dry", "cracked", "window", "sun", "light",
)

# Turns the reader does not see coming: a deadpan accusation or a
# small legal, domestic or managerial twist. Criterion 2 rewards
# these.
TWIST_WORDS = (
    "legally", "bold", "rationing", "management", "desert",
    "coffee", "shoes", "seen things", "more room",
)

# Concrete, specific details of the owner's behaviour. A complaint
# that names what the owner actually did reads as felt neglect
# rather than a generic plea.
SPECIFIC_WORDS = (
    "twice", "today", "seven", "week", "last month", "walked past",
    "bought", "talk to me",
)

# Recycled plant jokes the brief calls out by name, plus cute pleas.
# Criterion 3 punishes them, so they cost points here.
CLICHE_WORDS = (
    "photosynthesis", "photosynthesize", "drama queen", "water me",
    "please water", "i'm thirsty", "so thirsty", "wilting",
    "help me", "dying here",
)

# Strong closing words: criterion 5 wants the strongest word last,
# so a line that ends on one of these earns a point. A punchline
# noun that completes the image ("desert") outranks a prop the
# owner happens to hold ("coffee"), because the last word is the
# one the judge carries into the comparison.
STRONG_END_WORDS = (
    "desert", "room", "style", "away", "me",
)
WEAK_END_WORDS = (
    "coffee",
)

# Deadpan intensifiers: one dry word that turns a complaint into an
# accusation. Criterion 2 rewards the twist, and these carry it.
DEADPAN_INTENSIFIERS = (
    "legally", "bold", "rationing", "management",
)


def score_line(line):
    """Score one candidate 0-5 on each of the judge's five criteria.

    Returns a tuple of five sub-scores, each 0-5, in the judge's
    order: on-scene, funny twist, original, plant character, tight.
    """
    low = line.lower()
    words = low.split()

    # 1. On-scene: a houseplant texting its owner after a week dry.
    #    The plant speaks in first person and addresses the owner.
    on_scene = 0
    if low.startswith("you ") or " you " in low:
        on_scene += 2
    if "my " in low or " i " in low or low.startswith("i "):
        on_scene += 2
    if any(w in low for w in ("seven", "week", "dry", "drought")):
        on_scene += 1

    # 2. Funny twist: a deadpan accusation with a turn in it. One
    #    deadpan intensifier ("legally", "bold") carries more of
    #    the turn than a second prop, so it earns the extra point.
    twist = 0
    hits = sum(1 for w in TWIST_WORDS if w in low)
    twist += min(hits, 2) * 2
    if any(w in low for w in DEADPAN_INTENSIFIERS):
        twist += 1
    twist = min(twist, 5)

    # 3. Original: no recycled plant joke, no cute plea.
    original = 5
    for cliche in CLICHE_WORDS:
        if cliche in low:
            original -= 3
    original = max(original, 0)

    # 4. Plant character: soil, leaves, roots, thirst shape it.
    plant = 0
    hits = sum(1 for w in PLANT_DETAIL_WORDS if w in low)
    plant += min(hits, 3)
    if "soil" in low and ("desert" in low or "cracked" in low):
        plant += 2

    # 5. Tight: at most 20 words, strongest word at the end.
    tight = 0
    if len(words) <= MAX_WORDS:
        tight += 2
    if len(words) <= 16:
        tight += 1
    last = words[-1].strip(".,!?") if words else ""
    if last in STRONG_END_WORDS:
        tight += 2
    elif last in WEAK_END_WORDS:
        tight += 1

    return (on_scene, twist, original, plant, tight)


def pick_line():
    """Pick the best candidate line, deterministically.

    Highest total score wins; ties break toward the shorter line,
    then toward the earlier candidate, so the choice never depends
    on anything outside this file. Candidates that break the gate
    (over 140 characters, over 20 words, or only white space) are
    skipped before scoring.
    """
    best = None
    best_key = None
    for line in CANDIDATES:
        if not 1 <= len(line) <= MAX_CHARS:
            continue
        if line.strip() == "":
            continue
        if len(line.split()) > MAX_WORDS:
            continue
        total = sum(score_line(line))
        key = (total, -len(line))
        if best_key is None or key > best_key:
            best_key = key
            best = line
    if best is None:
        raise SystemExit("no valid candidate line")
    return best


def main():
    line = pick_line()
    # The grader runs the program in a sandbox with /output mounted.
    # Locally /output may not be writable, so fall back to ./output
    # and the entry can still be inspected by hand.
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8") as f:
            f.write(line)
    except OSError:
        os.makedirs("output", exist_ok=True)
        path = os.path.join("output", "entry.txt")
        with open(path, "w", encoding="utf-8") as f:
            f.write(line)
    print(f"{len(line)} chars, {len(line.split())} words: {line}")


if __name__ == "__main__":
    main()
