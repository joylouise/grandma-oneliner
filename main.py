"""Grandma's Funniest One-Liner (make.fun entry).

Writes exactly one line (99 of max 120 characters) to /output/entry.txt.
Deterministic, standard library only, no network. Sunday is coming, sweetie.
"""
import os

LINE = "I told the ladies at bridge you're a doctor now. You have until Sunday to become one. Love, Grandma"


def main():
    assert 1 <= len(LINE) <= 120, "gate: 1-120 characters"
    assert "\n" not in LINE and LINE.strip(), "gate: one non-blank line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
