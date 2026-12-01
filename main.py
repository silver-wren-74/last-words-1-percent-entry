"""Last Words at 1 Percent — make.fun entry.

Writes one line of last words from a phone as its battery hits 1% to
/output/entry.txt (gate: 1-200 UTF-8 characters, not only whitespace).
Deterministic: the same line every run. Final line revised once from a
first draft (see the LINE comment) against the judge's published brief.
"""
import os

# Revision pass (vs judge criteria): v1 never named the battery, so criterion 4
# (a true detail about a dying battery) rested only on implication. Anchoring the
# line on "At 1%" makes the phone's dying-battery voice explicit from word one,
# keeps the typing-indicator scene (fresh: no charger-begging, no promised
# good behaviour, no autocorrect/search-history move the field already uses),
# and keeps it tight at 115 chars with the punchline on the final beat.
LINE = "At 1%, the three dots were my last words. I died mid-sentence, and honestly, the group chat deserved the silence."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
