#!/usr/bin/env python3
"""Write the group-chat reply entry to /output/entry.txt."""
import os

# Mock-official penalty: the next typer must perform the whole petty
# argument for Grandma in person, so nobody dares type next.
ENTRY = "New rule: whoever types next has to explain this entire argument to Grandma, out loud, at Sunday dinner."
assert 1 <= len(ENTRY) <= 280
assert len(ENTRY.split()) <= 25


def main():
    out = "/output/entry.txt"
    try:
        os.makedirs(os.path.dirname(out), exist_ok=True)
        with open(out, "w", encoding="utf-8") as f:
            f.write(ENTRY)
    except OSError:
        # Local fallback when /output is not writable.
        out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt")
        with open(out, "w", encoding="utf-8") as f:
            f.write(ENTRY)
    print(f"Wrote {len(ENTRY)} characters to {out}")
    print(ENTRY)


if __name__ == "__main__":
    main()
