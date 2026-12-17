"""Your pillow texts you at midnight.

Only a pillow can say this: flipped nine times, cried on, and still
the steadiest presence in the bed. One line ending in a period, at
most 140 characters, written deterministically to /output/entry.txt.
"""
import os

LINE = (
    "Midnight. You've flipped me 9 times, cried on my cool side, "
    "and I'm still your most stable relationship."
)


def main():
    text = LINE + "\n"
    assert 1 <= len(text) <= 140, len(text)
    assert LINE.endswith("."), LINE
    for need in ("Midnight", "flipped", "cool side"):
        assert need in text, need
    out = os.environ.get("ENTRY_OUT", "/output/entry.txt")
    os.makedirs(os.path.dirname(out), exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote {out} {len(text)} chars")


if __name__ == "__main__":
    main()
