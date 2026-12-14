#!/usr/bin/env python3
"""One line to your boss you'd never send -- final-round polish.

Brief: one line, at most 200 characters, naming the exact moment,
judged head to head on humour, specificity and relatability. The
grader gate is entry.txt: UTF-8, one line, 1-200 characters.

Earlier rounds: a karaoke / stolen-credit line finished 3138 of 4263,
then a Calibri 11.5 / losses-at-true-size line finished 1844 of 4758.
Both angles are retired for the final, along with the crowded
per-my-last-email, we-are-a-family, got-a-sec and 4:59-invite angles
seen around that second result.

Three original candidates drafted in this session for the final:

A (CHOSEN) "At Tuesday's 2:12 review you scored my communication
   3/5 -- in a 38-word email you sent to the wrong Priya."
   (the shipped line uses an em dash in place of the double hyphen
   shown here)
   The exact moment is named (Tuesday, 2:12, the review), the
   evidence is countable (3/5, 38 words), and the boss convicts
   himself: the verdict on my communication was delivered to the
   wrong person. The name Priya lands last, so the twist is the
   final word of the setup and nothing explains it afterwards.
   It is unmistakably unsendable -- saying it in the room would
   prove his score and end the conversation.

B (rejected) "You banned reply-all at 9:02, then reply-all'd the
   ban to 312 people, including the client named in paragraph two."
   Specific and self-owning, but reply-all mechanics are a
   well-trodden office-joke chassis, and the client detail needs a
   beat of explanation the chosen line does not.

C (rejected) "You told the client at 11:30 I was on leave while I
   was under your desk plugging in the projector you kicked loose."
   A vivid physical scene, yet it reads staged rather than lived,
   and the humour is slapstick where the brief rewards the
   recognisable, unsendable truth.

The program joins the chosen line from its beats, checks the brief
and its pinned shape, prints it, and writes it byte-exact to
$MAKEFUN_OUTPUT_DIR/entry.txt (fallback ./entry.txt), then reads
the file back. Deterministic; Python 3 standard library only.
"""

import hashlib
import os
import sys

# Beats of the chosen line, in order: moment, verdict, evidence, twist.
BEATS = (
    "At Tuesday's 2:12 review",
    "you scored my communication 3/5",
    "— in a 38-word email",
    "you sent to the wrong Priya.",
)

# Pinned shape, measured on the first assembly run.
PIN_WORDS = 20
PIN_CHARS = 106
PIN_BYTES = 108
PIN_SHA256 = "6522e69305a2fb21e75d489fdb9b5e2a8022ea702c924cc7917e6ecc97ca3bbc"

# Retired earlier-round angles and generic boss-joke phrases.
BANNED = (
    "karaoke",
    "calibri",
    "true size",
    "per my last email",
    "family here",
    "got a sec",
    "circle back",
    "synergy",
    "touch base",
    "quick sync",
    "going forward",
)


def assemble() -> str:
    """Join the four beats into the single entry line."""
    return " ".join(BEATS)


def check(line: str) -> None:
    """Raise if the line breaks the brief or drifts from its pins."""
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be exactly one line")
    if not 1 <= len(line) <= 200:
        raise ValueError(f"entry must be 1-200 characters, got {len(line)}")
    if not line.endswith("."):
        raise ValueError("entry must end with a full stop")
    if line.count(".") != 1:
        raise ValueError("entry must be a single sentence")
    lowered = line.lower()
    for phrase in BANNED:
        if phrase in lowered:
            raise ValueError(f"banned phrase present: {phrase!r}")
    for anchor in ("Tuesday's", "2:12", "3/5", "38-word", "Priya"):
        if line.count(anchor) != 1:
            raise ValueError(f"anchor must appear exactly once: {anchor!r}")
    positions = [line.index(beat) for beat in BEATS]
    if positions != sorted(positions):
        raise ValueError("beats out of order")
    if not line.endswith(BEATS[-1]):
        raise ValueError("the twist must land last")
    if len(line.split()) != PIN_WORDS:
        raise ValueError(f"pinned word count drifted: {len(line.split())}")
    if len(line) != PIN_CHARS:
        raise ValueError(f"pinned char count drifted: {len(line)}")
    if len(line.encode("utf-8")) != PIN_BYTES:
        raise ValueError(f"pinned byte count drifted: {len(line.encode())}")
    digest = hashlib.sha256(line.encode("utf-8")).hexdigest()
    if digest != PIN_SHA256:
        raise ValueError(f"pinned SHA-256 drifted: {digest}")


def main() -> int:
    line = assemble()
    check(line)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "."
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    data = line.encode("utf-8")
    with open(path, "wb") as handle:
        handle.write(data)
    os.chmod(path, 0o644)
    with open(path, "rb") as handle:
        if handle.read() != data:
            raise ValueError("entry.txt read-back mismatch")
    print(line)
    return 0


if __name__ == "__main__":
    sys.exit(main())
