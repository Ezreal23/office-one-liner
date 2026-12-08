#!/usr/bin/env python3
"""Write one office joke (<=280 chars) to /output/entry.txt.

Line: "I asked IT for a second monitor and got a lecture on
mindfulness. I now meditate on one screen." (95 characters)

Judge criteria (in order): squarely about office life; laugh on a
twist the setup earns, not a self-explaining pun or predictable
punchline; fresh, no stock lines; tight, every word toward the punch;
reads as something a real coworker would say out loud. The joke: the
mindfulness lecture becomes the solution — one screen, one meditation.
"""

import os

TEXT = "I asked IT for a second monitor and got a lecture on mindfulness. I now meditate on one screen."

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)
    # Read back and verify: exact text, 1-280 chars, not only whitespace.
    with open("/output/entry.txt", encoding="utf-8") as f:
        back = f.read()
    assert back == TEXT, "read-back mismatch"
    assert 1 <= len(back) <= 280, f"length {len(back)} out of gate"
    assert back.strip(), "entry is only whitespace"
    print(f"entry ok: {len(back)} chars")

if __name__ == "__main__":
    main()
