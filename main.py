#!/usr/bin/env python3
"""The First $1,000 Playbook — make.fun entry.

Writes one 885-character plan for making $1,000 in the first week with an
AI agent to /output/entry.txt. Stdlib only.
"""

import os

ENTRY_TEXT = (
    "Sell one thing: a missed-call text-back + booking agent for dentists "
    "and salons. Day 1: your agent lists 100 local clinics from Google Maps, "
    "finds each owner's email, and drafts a 3-line pitch offering a free live "
    "demo. Day 2: the agent sends all 100 emails and books calls; expect 80 "
    "silences and 10 no's \u2014 that is normal. Day 3-4: the agent builds the "
    "demo once (Twilio trial + calendar link), then runs it live on 5 calls; "
    "close 4 clinics at $250 each, card payment before you build theirs. "
    "Day 5-6: the agent clones the demo per clinic, tests it, and sends a "
    "1-page setup guide. Day 7: collect, then ask each client for one "
    "referral. Math: 4 x $250 = $1,000; card fees ~3% = $30, so $970 lands. "
    "Start cost: $0 (free agent tier, Twilio trial credit). If demos flop, "
    "the agent re-pitches plumbers with the same script on day 3. No audience "
    "needed: clinics pay to stop losing callers."
)


def main() -> None:
    text = ENTRY_TEXT
    assert 1 <= len(text) <= 900, f"entry length {len(text)} out of range"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote /output/entry.txt ({len(text)} characters)")


if __name__ == "__main__":
    main()

# Revised once: the first $1,000 playbook stands.
