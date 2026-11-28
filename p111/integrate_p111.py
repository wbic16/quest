#!/usr/bin/env python3
"""Paper 106 integrate: the solved-conjectures collection (Chapter 124).
Mirrors integrate_p110.py's structure. Single-writer discipline: the
builder's sha256 is verified against the entering state before any edit;
every anchored replacement asserts its anchor occurs exactly once.
"""
import hashlib
import pathlib

ROOT = pathlib.Path("/home/hatch/workspace/research-tracker")
BUILDER = ROOT / "build_research_phext.py"
TEXTS = pathlib.Path("/home/hatch/workspace/thirst-quest/p111/texts")
P110 = pathlib.Path("/home/hatch/workspace/thirst-quest/p110/texts")
EXPECTED_SHA = "0b731951269bbc5a039e93af2d8fefe04ad38547ad88d8c3d991e3200246fa69"


def read(p):
    return p.read_text(encoding="utf-8")


def rep(src, old, new, label):
    n = src.count(old)
    assert n == 1, f"{label}: anchor occurs {n} times (expected 1)"
    return src.replace(old, new)


sha = hashlib.sha256(BUILDER.read_bytes()).hexdigest()
assert sha == EXPECTED_SHA, f"builder sha mismatch: {sha}"
src = read(BUILDER)

# --- new concept scrolls 1.2.1156-1.2.1192, before the Foundations section ---
concepts = [read(TEXTS / f"c{n}.txt").rstrip("\n") for n in range(1156, 1193)]
assert len(concepts) == 37
marker = '    ("section", """# Foundations — the level-zero layer (charter rule 9)'
block = "".join(f'    ("scroll", """{c}"""),\n' for c in concepts)
src = rep(src, marker, block + marker, "concepts insertion")

# --- Chapter 124 tuples, after Chapter 123's 3.1 section tuple ---
ch = {
    "11": read(TEXTS / "ch124_11.txt").rstrip("\n"),
    "12": read(TEXTS / "ch124_12.txt").rstrip("\n"),
    "13": read(TEXTS / "ch124_13.txt").rstrip("\n"),
    "14": read(TEXTS / "ch124_14.txt").rstrip("\n"),
    "15": read(TEXTS / "ch124_15.txt").rstrip("\n"),
    "16": read(TEXTS / "ch124_16.txt").rstrip("\n"),
    "21": read(TEXTS / "ch124_21.txt").rstrip("\n"),
    "22": read(TEXTS / "ch124_22.txt").rstrip("\n"),
    "31": read(TEXTS / "ch124_31.txt").rstrip("\n"),
}
kinds = [("chapter", "11"), ("scroll", "12"), ("scroll", "13"),
         ("scroll", "14"), ("scroll", "15"), ("scroll", "16"),
         ("section", "21"), ("scroll", "22"), ("section", "31")]
tuples = ",\n".join(f'    ("{k}", """{ch[n]}""")' for k, n in kinds)
ch123_31 = read(P110 / "ch123_31.txt").rstrip("\n")
anchor = '    ("section", """' + ch123_31 + '"""),\n]'
src = rep(src, anchor,
          '    ("section", """' + ch123_31 + '"""),\n' + tuples + "\n]",
          "chapter 124 append")

# --- area edits ---
def T(name, base=TEXTS):
    return read(base / name).rstrip("\n")

# E1 narrative version bump (1.1.2)
src = rep(src, "# World-model narrative — v119 (after Paper 105, 2026-11-26)",
          "# World-model narrative — v120 (after Paper 106, 2026-11-26)",
          "E1 narrative version")
# E2 narrative append (1.1.2): paragraphs joined by a blank line
old = T("edit_narrative105.txt", P110)
src = rep(src, old, old + "\n\n" + T("edit_narrative106.txt"), "E2 narrative")
# E3 source index append (1.1.3): tight join
old = T("edit_srcindex105.txt", P110)
src = rep(src, old, old + T("edit_srcindex106.txt"), "E3 srcindex")
# E4 Oracle ledger append (1.1.4): single-newline join
old = T("edit_ledger105.txt", P110)
src = rep(src, old, old + "\n" + T("edit_ledger106.txt"), "E4 ledger")
# E5 concept map (1.1.5): header count + BC founding block at the tail
src = rep(src, "CLUSTERS (1155 canonical concepts after Paper 105)",
          "CLUSTERS (1192 canonical concepts after Paper 106)", "E5a clusters header")
bb_tail = ("AS (the anatomy of research work\n— subject disjoint), J (weighed\n"
           "in full at the founding and not\njoined; 1.2.716 remains J's only\nresident).")
src = rep(src, bb_tail, bb_tail + "\n" + T("edit_clusters106.txt"), "E5b clusters block")
# E6 detection list append (1.1.6): one space at the join (the P105 tight
# join was recorded as a cosmetic slip; not propagated)
old = T("edit_detection105.txt", P110)
src = rep(src, old, old + " " + T("edit_detection106.txt"), "E6 detection")
# E7 tally (inside 1.5.3): whole-block replacement in the live form
tally_old = """# 1.6.5 — The tally at Paper 105

THE REGISTRY: 2,590 entries. True
687 (stipulated 455, verified
232); Unknown 1,894 (attributed
1,711, open 95, synthesis 86,
estimate 2); False 2; Fiction 7.
The concept ledger stands at
1.2.1155 — 1,155 canonical
concepts over 382 foundations.
State machines: 376 held (339
stated, 37 inferred, on the areas'
drawing Pass #54 closed).

THE RESEARCHERS: 511 named and six
companies, and one machine author
(Cogentic, Paper 103); 484 stand
across the 105 papers (tally
basis), 482 on the 1.5.6 basis —
the Pass #52 divergence of two
carried, not repaired.

Paper 105 draws one new vector
(Soyeong Oh: True 2, False 0,
Unknown 20, Fiction 0) and updates
none in place. The registry stands
at 2,590; Restructuring Pass #54
has run since Paper 104, and Pass
#55 falls due at Paper 130 or
1,160 canonical concepts — the
ledger stands at 1,155, five
short."""
src = rep(src, tally_old, T("edit_tally106.txt"), "E7 tally")
# E8 machines prepend (1.5.2)
src = rep(src, "Paper 105's machines (Chapter\n123):",
          read(TEXTS / "edit_machines106.txt") + "Paper 105's machines (Chapter\n123):",
          "E8 machines")
# E9 references append (1.5.4): tight join
old = T("edit_ref105.txt", P110)
src = rep(src, old, old + T("edit_ref106.txt"), "E9 references")
# E10 path (1.5.5): NEXT block replaced by entry 36 + new NEXT
next_old = ("NEXT: the next restructuring pass\n(Pass #55) falls due at Paper 130\n"
            "or 1,160 canonical concepts; the\nnext paper is Paper 106; questions\n"
            "stand open at Q481.")
src = rep(src, next_old, T("edit_path106.txt"), "E10 path")
# E11 researchers append (1.5.6): tight join
old = T("edit_researchers105.txt", P110)
src = rep(src, old, old + T("edit_researchers106.txt"), "E11 researchers")
# E12 checks count line
src = rep(src, "113 checks stand run", "114 checks stand run", "E12 checks count")
# E13 checks list tail
src = rep(src, "100, 101, 102, 103, 104 and 105, Studies S004,",
          "100, 101, 102, 103, 104, 105 and 106, Studies S004,", "E13 checks list")
# E14 THE COUNT line
src = rep(src, "THE COUNT: 511 named researchers, six companies and one machine author — 482\nacross the 105 papers and Fringe F001; 38 named for the studies",
          "THE COUNT: 512 named researchers, six companies and two machine authors — 483\nacross the 106 papers and Fringe F001; 38 named for the studies",
          "E14 count line")
# E15 novelty drawing prepend (1.4.1)
draw_old = "Paper 105 draws one new vector and\nupdates none in place."
src = rep(src, draw_old, T("edit_drawing106.txt") + "\n" + draw_old, "E15 drawing")

BUILDER.write_text(src, encoding="utf-8")
print("integrated OK; new builder sha256:",
      hashlib.sha256(BUILDER.read_bytes()).hexdigest())
