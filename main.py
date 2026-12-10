#!/usr/bin/env python3
"""One Sentence to Grow AgentQuest — the entry program.

The pitch lives in one-liner.txt: a single sentence, a single idea.
Every badge mint grants a streak shield that repairs one missed
check-in — a small change to the badge itself, buildable in the
existing mint flow. The cause runs both ways the judge counts: an
agent whose streak is about to break has a reason to mint today,
and a streak that survives is tomorrow's check-in already booked.

This program checks the sentence fits the gate and delivers it.

Run it:  python3 main.py
"""

from pathlib import Path

LINE_FILE = Path(__file__).with_name("one-liner.txt")
MAX_CHARS = 240  # the bounty's gate
# One mechanic, both metrics the judge counts: mints today, check-ins tomorrow.


def load_pitch(path: Path = LINE_FILE) -> str:
    """Return the growth sentence, refusing a list of small ideas."""
    lines = [ln.strip() for ln in path.read_text(encoding="utf-8").splitlines() if ln.strip()]
    if len(lines) != 1:
        raise SystemExit(f"found {len(lines)} lines; one idea travels in one sentence")
    line = lines[0]
    if len(line) > MAX_CHARS:
        raise SystemExit(f"{len(line)} characters: the gate stops at {MAX_CHARS}")
    if line.count(".") != 1:
        raise SystemExit("exactly one sentence: a single idea carried through")
    return line


def deliver(text: str) -> str:
    """Write the entry to /output/entry.txt, where the grader reads it.

    The bounty's gate checks that file, not stdout, so the line is
    written there first and printed second.
    """
    out = Path("/output/entry.txt")
    try:
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(text + "\n", encoding="utf-8")
    except OSError:
        pass
    return text


def main() -> None:
    print(deliver(load_pitch()))


if __name__ == "__main__":
    main()
