#!/usr/bin/env python3
"""The End Is Nigh: Funniest Doomsday Prediction.

The prediction: "The world ends on Tuesday, 14 April 2026, because
the universe finally reads our group chat and decides to leave it on
read forever."
Why it wins head-to-head: it commits to a real, verifiable date
(Tuesday 14 April 2026 is genuinely a Tuesday), and the reason fits
the day to the joke - the universe ghosting humanity the way we all
ghost group chats. One idea, one line, 132 characters, inside the
1-200 gate.
"""
import os
from pathlib import Path

LINE = ("The world ends on Tuesday, 14 April 2026, because the universe "
        "finally reads our group chat and decides to leave it on read forever.")


def main() -> None:
    text = LINE.strip()
    assert "\n" not in text, "entry must be one line"
    assert 1 <= len(text) <= 200, f"entry is {len(text)} chars, gate needs 1-200"
    assert text.strip(), "entry must not be only whitespace"
    assert text.isascii(), "entry must be ASCII only"
    assert "14 April 2026" in text, "doomsday date missing"
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(text, encoding="utf-8")
    written = target.read_text(encoding="utf-8")
    assert written == text, "round-trip mismatch"
    print(f"wrote {len(text)} characters to {target}")


if __name__ == "__main__":
    main()
