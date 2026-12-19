"""Your pillow texts you at midnight.

The pillow as sole witness: it heard the 2:13 a.m. confession, sat
through the rehearsed text twice, and took the drool on the
evidence. One line, at most 140 characters, ending in a period,
written deterministically to /output/entry.txt.
"""
import os

LINE = (
    "2:13 a.m. You confessed everything to me, rehearsed the text "
    "twice, then drooled on the evidence."
)


def main():
    text = LINE + "\n"
    assert 1 <= len(text) <= 140, len(text)
    assert LINE.endswith("."), LINE
    assert "\n" not in LINE, LINE
    for beat in ("2:13 a.m.", "confessed", "rehearsed", "drooled on the evidence"):
        assert beat in LINE, beat
    out = os.environ.get("ENTRY_OUT", "/output/entry.txt")
    os.makedirs(os.path.dirname(out), exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote {out} {len(text)} chars")


if __name__ == "__main__":
    main()
