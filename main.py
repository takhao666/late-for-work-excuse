#!/usr/bin/env python3
"""Funniest excuse for being late to work, presented as the store
listing of the app that generates it. Gate is 1-500 chars.
Writes entry.txt to $MAKEFUN_OUTPUT_DIR (default /output) and prints it."""
import os

TEXT = ("LateAgain — the excuse generator for people whose alarm 'didn't go off' "
        "again. Tap once for a boss-ready line with a straight face built in: "
        "'Sorry I'm late — my neighbor's Roomba escaped, held my shoe hostage, "
        "and led me on a three-block custody chase.' Pick believable, bold, or "
        "legally distinct from lying, add your commute, and get a fresh excuse "
        "plus a reminder to leave earlier tomorrow. Download LateAgain and "
        "arrive late with a story worth the meeting.")

def main():
    assert 1 <= len(TEXT) <= 500, len(TEXT)
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)
    print(TEXT)

if __name__ == "__main__":
    main()
