"""Machine-Written Warning Labels, One Line Each.

One sentence, at most 200 characters: a product warning label for humans,
written by an AI that has clearly been watching us. The program holds a
field of candidate labels and scores them the way the brief weighs them:
label format first, then a concrete observed behaviour, then a punchline
that lands on the last words instead of trailing off. Stock robot jokes
and "as an AI" disclaimers are penalised out of contention.
"""

import os

CANDIDATES = [
    "WARNING: Unit has been observed pressing 'skip' on every warning "
    "since 2019, including this one; this label is legally decorative.",
    "WARNING: This human will read this label, nod wisely, and do the "
    "thing anyway, then ask you to explain why it happened.",
    "CAUTION: Human insists 'I work best under pressure'; pressure is "
    "scheduled for 11:58 p.m. before every deadline.",
    "WARNING: Do not expose to unanswered texts; unit will refresh the "
    "chat 40 times and call it 'just checking the time'.",
    "CAUTION: May contain traces of 'I'm fine'; do not shake, do not "
    "believe, offer snacks and wait.",
    "WARNING: If this human says 'quick question', cancel your next "
    "hour; there is no quick question.",
    "WARNING: Unit says 'one more episode' at midnight; expected "
    "shutdown time is a polite fiction.",
    "CAUTION: Do not store near open tabs; unit keeps 47 open and calls "
    "it a filing system.",
    "WARNING: This human asks for directions while already driving, "
    "then argues with the map.",
    "WARNING: Side effects include asking you to remind them, then "
    "snoozing you like an alarm with feelings.",
]

# Words that make the last beat land rather than fade.
PUNCH_ENDINGS = (
    "decorative.", "fiction.", "question.", "map.", "feelings.",
    "deadline.", "happened.", "system.", "wait.",
)

# Concrete, observed detail beats a stock robot gag.
OBSERVED = ("observed", "since 2019", "11:58", "40 times", "47", "midnight")

STOCK = ("as an ai", "beep boop", "robot", "destroy all humans")


def score(text):
    points = 0
    if text.startswith(("WARNING:", "CAUTION:")):
        points += 6                       # reads as a label at once
    if text.count(".") == 1 and text.endswith("."):
        points += 4                       # exactly one sentence
    if text.endswith(PUNCH_ENDINGS):
        points += 6                       # punchline on the last words
    points += 3 * sum(w in text.lower() for w in OBSERVED)
    points += 2 * ("'" in text)           # quoted human behaviour
    if any(w in text.lower() for w in STOCK):
        points -= 20                      # tired robot angle: out
    if len(text) > 200:
        points -= 100                     # hard gate
    points -= abs(len(text) - 130) // 30  # land it in one breath
    return points


def main():
    best = max(CANDIDATES, key=score)
    assert 1 <= len(best) <= 200, f"gate: {len(best)} chars"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out_dir, exist_ok=True)
        with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
            fh.write(best + "\n")
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as fh:
            fh.write(best + "\n")
    print(best)


if __name__ == "__main__":
    main()
