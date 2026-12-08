"""Your Houseplant's One-Line Review of You.

Writes the houseplant's one-line performance review of its caretaker
to /output/entry.txt. Fully deterministic: no wall clock, no randomness,
no network, no input data, no model calls. Every run writes the same bytes.
The line is judged on plant voice first, then comic timing, originality,
and economy — so it stays concrete (pot, sun, water) and lands its verdict
in the final clause.
"""

from pathlib import Path

LINE = (
    "I'm pot-bound, sun-starved, and watered only when I faint — "
    "yet you tell guests I'm thriving. "
    "Verdict: great storyteller, terrible landlord."
)


def main() -> None:
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    text = LINE.strip()
    assert 1 <= len(text) <= 199, f"line is {len(text)} chars, must be 1-199"
    assert text.strip(), "line must not be only whitespace"
    assert "\n" not in text, "line must be a single line"
    output.write_text(text, encoding="utf-8")


if __name__ == "__main__":
    main()
