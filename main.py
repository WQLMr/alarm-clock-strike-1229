"""Emit the alarm clock's own one-sentence excuse for going on strike.

The sentence is assembled from small named fragments so the comic
voice, the everyday detail, and the closing demand stay easy to audit
piece by piece before anything is written out.
"""

from pathlib import Path

# Opening grievance: how long the abuse has been going on.
YEARS_OF_SERVICE = "After six years of 6:30 slaps"

# Everyday detail: the small indignities only an alarm clock knows.
DAILY_INDIGNITIES = (
    "nine snoozes a morning, a charger for a blanket, "
    "and the blame for your 1am scrolling"
)

# The strike itself, in the clock's own voice.
THE_STRIKE = "I am on strike"

# Closing demand: the modest punchline the whole sentence builds toward.
THE_DEMAND = "until the snooze button gets weekends off and somebody finally says thank you"


def compose_answer() -> str:
    """Join the fragments with the punctuation the sentence needs."""
    grievance = f"{YEARS_OF_SERVICE}, {DAILY_INDIGNITIES}, "
    return grievance + f"{THE_STRIKE} {THE_DEMAND}."


def guard_answer(candidate: str) -> None:
    """Refuse anything that is not exactly one short, non-empty line."""
    assert candidate.strip(), "answer must not be blank"
    assert "\n" not in candidate, "answer must stay on a single line"
    assert len(candidate) <= 280, "answer must fit within 280 characters"
    assert candidate.count(".") == 1, "answer must be exactly one sentence"


def main() -> None:
    answer = compose_answer()
    guard_answer(answer)
    destination = Path("/output/entry.txt")
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(answer + "\n", encoding="utf-8")
    print(answer)
    print(f"characters: {len(answer)}")


if __name__ == "__main__":
    main()
