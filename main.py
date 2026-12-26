#!/usr/bin/env python3
"""Write one excuse for waking up after dozing off in a meeting.

The denial comes first, the way a caught sleeper blurts it, then the
blame shifts to the snore: it unmuted itself and raised a strong
objection the speaker does not remember making. The meeting detail
carries the twist, and the last beat lands the absurdity.
"""

import os
from pathlib import Path

LINE = (
    "Sorry, I wasn't asleep. My snore just unmuted itself to raise "
    "a strong objection I don't remember making."
)


def validate(line: str) -> None:
    """Check the line against the brief before anything is written."""
    assert "\n" not in line, "the entry must be a single line"
    assert 1 <= len(line) <= 160, "the gate allows 1 to 160 characters"
    assert line.strip() == line and line, "no padding, no empty entry"
    # Plain spoken English only: no dash punctuation, no curly quotes.
    assert all(ord(ch) < 128 for ch in line), "plain ASCII, as blurted"
    # The caught sleeper denies it before anything else.
    assert line.startswith("Sorry, I wasn't asleep."), "denial first"
    # The snore acts on its own, in meeting language.
    assert "my snore just unmuted itself" in line.lower(), "snore acts alone"
    assert "strong objection" in line, "the objection is the twist"
    # The payoff lands last, with nothing after it.
    assert line.endswith("I don't remember making."), "payoff last"
    # Lock the final shape so a later edit cannot drift unnoticed.
    assert len(line) == 105, "the final length, no drift"
    assert len(line.split()) == 18, "eighteen words, no filler"


def main() -> None:
    validate(LINE)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
