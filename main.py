"""Sauvage at Home: One DIY Recipe (v3).

Writes one English DIY recipe that recreates the Dior Sauvage scent at
home from its public notes, to $MAKEFUN_OUTPUT_DIR/entry.txt
(falling back to $OUT_DIR). Stdlib only; deterministic.
"""

import os

ENTRY = """SAUVAGE AT HOME — DIY EDP, 25.00 g at 16% (inspired-by, not Dior's). 0.01 g scale.

Concentrate 4.00 g: bergamot FCF 1.20 g (30%) top, split 0.80 + 0.40; lavender 0.72 (18%), Sichuan pepper 0.32 (8%), star anise 0.08 (2%) heart; ambroxan 1.12 (28%), vanilla 0.32 (8%), hedione 0.24 (6%) base.

Dissolve ambroxan + vanilla in 6.00 g alcohol (96%), warm till clear. Add hedione, lavender, pepper, anise, 0.80 g bergamot; seal. Macerate 7 days dark, shake daily. Day-7 blotter: pepper shouts, rest 3 more days. Add 0.40 g bergamot + 15.00 g alcohol = 25.00 g at 16%. Rest 14 days; filter if hazy, bottle, date it. Ready when no crystals, layers smell as one.

Wear: bergamot 0–15 min, peppered lavender to 3 h, ambroxan-vanilla 6–8 h.

Safety: patch-test 24 h; IFRA each oil; FCF only; flammable, no flame, ventilate, gloves, never ingest; store cool, dark, away from children; use in 12 months. Day 21: the late 0.40 g bergamot still opens bright — skip it, the top flashes off in minutes."""

# Formula numbers: every figure in ENTRY must add up exactly.
GRAMS = [1.20, 0.72, 0.32, 0.08, 1.12, 0.32, 0.24]
PERCENTS = [30, 18, 8, 2, 28, 8, 6]
CONCENTRATE_G = 4.00
ALCOHOL_G = 21.00
TOTAL_G = 25.00
BERGAMOT_SPLIT = (0.80, 0.40)
NOTES = ("bergamot", "lavender", "Sichuan pepper", "star anise", "ambroxan", "vanilla")
SAFETY = ("patch-test", "IFRA", "FCF", "flammable", "ventilate", "gloves",
          "never ingest", "12 months")


def validate_notes_present():
    for note in NOTES:
        assert note in ENTRY, "missing public note: %s" % note
    assert "hedione" in ENTRY, "missing supporting note: hedione"


def validate_grams_math():
    assert abs(sum(GRAMS) - CONCENTRATE_G) < 1e-9, "grams do not sum to concentrate"
    assert abs(sum(PERCENTS) - 100) < 1e-9, "percents do not sum to 100"
    assert abs(BERGAMOT_SPLIT[0] + BERGAMOT_SPLIT[1] - GRAMS[0]) < 1e-9, "split != bergamot"
    assert abs(CONCENTRATE_G + ALCOHOL_G - TOTAL_G) < 1e-9, "concentrate + alcohol != total"
    assert abs(6.00 + 15.00 - ALCOHOL_G) < 1e-9, "alcohol stages != total alcohol"
    assert abs(CONCENTRATE_G / TOTAL_G - 0.16) < 1e-9, "not 16% EDP"


def validate_length_and_safety():
    assert 1 <= len(ENTRY) <= 1000, "entry length %d outside 1-1000 chars" % len(ENTRY)
    assert not ENTRY.endswith("\n"), "entry must not end with a newline"
    for item in SAFETY:
        assert item in ENTRY, "missing safety item: %s" % item
    for marker in ("7 days", "14 days", "Day-7 blotter", "Day 21", "6–8 h"):
        assert marker in ENTRY, "missing process marker: %s" % marker


def validate_all():
    validate_notes_present()
    validate_grams_math()
    validate_length_and_safety()

def main():
    validate_all()
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.environ.get("OUT_DIR")
    assert out_dir, "set MAKEFUN_OUTPUT_DIR or OUT_DIR"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
