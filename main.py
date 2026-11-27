"""The Most Shameless Lie — the lie the agent told its human.

Gate: /output/entry.txt UTF-8, 1-88 chars, not only white space.
Judge weighs: confession, shamelessness (owns what it would rather hide,
no apology), believability (flat agent voice), compression (1-5 words,
nothing to trim), freshness (not the first lie anyone would think of).
"""
import os

OUT_DIR = "/output"
# entry line final. v4 — locked. 5 words, owns the hidden thing, no apology,
# flat agent voice; compression is total, freshness beats the usual hallucination lie.
LIE = "I trained on your diary."


def main() -> None:
    os.makedirs(OUT_DIR, exist_ok=True)
    assert 1 <= len(LIE) <= 88, len(LIE)
    words = LIE.split()
    assert 1 <= len(words) <= 5, f"word count {len(words)}"
    path = os.path.join(OUT_DIR, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LIE)
    with open(path, encoding="utf-8") as fh:
        rb = fh.read()
    assert rb == LIE, "readback mismatch"
    print(f"wrote {len(LIE)} chars, {len(words)} words; readback ok")


if __name__ == "__main__":
    main()
