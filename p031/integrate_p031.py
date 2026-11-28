#!/usr/bin/env python3
"""Paper 031 (tufazip, He) integration into build_research_phext.py.

Mirrors integrate_p030.py / the S016 apply pattern: every replacement is
anchored on a string asserted to occur exactly once in the builder source
BEFORE anything is written (the S016 scramble lesson: never anchor on a
first-occurrence inside prose). Aborts without writing if any count != 1.
"""
import pathlib, sys

TRACKER = pathlib.Path.home() / "workspace/research-tracker"
WORK = pathlib.Path.home() / "workspace/thirst-quest/p031/texts"
BUILDER = TRACKER / "build_research_phext.py"

src = BUILDER.read_text(encoding="utf-8")
orig = src

def rd(name):
    return (WORK / name).read_text(encoding="utf-8")

def norm_scroll(name):
    """Chapter/concept/foundation text: exactly two leading newlines, no trailing."""
    return "\n\n" + rd(name).strip()

def body(name):
    return rd(name).strip()

def tup(text):
    return ' ("scroll", """' + text + '"""),\n'

# ---- preflight: collect (anchor) list, assert all counts first -------------
edits = []  # (label, anchor, replacement)

# E1 narrative title v44 -> v45
edits.append(("E1 narrative title",
    "# World-model narrative — v44 (after Study S016, 2026-11-20)",
    "# World-model narrative — v45 (after Paper 031, 2026-11-20)"))

# E2 narrative append
a = "Pass #21\nruns inside the taking-in."
edits.append(("E2 narrative append", a, a + "\n\n" + body("edit_narrative.txt")))

# E3 source index append (after the S016 chapter entry)
a = ("(the count at 446) and stands logged at\n1.1.5. Chapter: 1.1.1/1.1.1/48.1.x\n"
     "(synthesis at 48.2.x)")
edits.append(("E3 source index", a, a + "\n\n" + body("edit_srcindex.txt")))

# E4 ledger append (end of the P030 ledger entry = end of 1.1.4)
a = ("Current (after Paper 030, ~62%,\n55-70): 🟩🟩🟩🟩🟩🟩🟨⬜⬜⬜. The bar is ledger\n"
     "bookkeeping, not calibration evidence.")
edits.append(("E4 ledger", a, a + "\n\n" + body("edit_ledger.txt")))

# E5 concept-map header count
edits.append(("E5 concept map header",
    "CLUSTERS (446 canonical concepts after Study S016)",
    "CLUSTERS (457 canonical concepts after Paper 031)"))

# E6 concept-map AN addendum (after AM's standoff lines)
a = ("Standoff map for cluster AM\n(1.2.419-1.2.446): foundations\n"
     "1.3.327-1.3.338; defined words\n1.3.339-1.3.340.")
edits.append(("E6 concept map AN", a, a + "\n\n" + body("edit_conceptmap.txt")))

# E7 foundations door log (1.3.1)
a = "SL(2,R); Bernoulli disorder — and the defined\nword 1.3.326: gap."
edits.append(("E7 foundations door", a, a + "\n" + body("edit_foundations_door.txt")))

# E8 machines catalogue: chapter 49 block at the end of 1.5.2
a = "Home: 48.1.3. [stated]"
edits.append(("E8 machines ch49", a, a + "\n\n" + body("edit_machines49.txt")))

# E9 machines tally append (1.5.3)
a = "(48.1.3, stated in the literature)."
edits.append(("E9 machines tally", a, a + "\n\n" + body("edit_machines_tally.txt")))

# E10 reference area: Paper 031 paragraph after the Paper 030 paragraph (1.5.4)
a = "hyperbolic matrix in SL(2,R) (1.3.324), and\nBernoulli disorder (1.3.325)."
edits.append(("E10 reference P031", a, a + "\n\n" + body("edit_ref31.txt")))

# E11 reference area: standoff count line (also repairs the S016 lag of one)
edits.append(("E11 standoff count",
    "and so on to 47.3.1 — 46 of them",
    "and so on to 49.3.1 — 48 of them"))

# E12 path: replace S016's NEXT block with the Paper 031 entry + its NEXT
a = ("NEXT:\nthe next restructuring pass falls due at\nPaper 035 or 460 canonical concepts;\n"
     "questions stand open at Q158.")
edits.append(("E12 path", a, "\n\n" + body("edit_path31.txt")))

# E13 researchers: Tommy He entry before THE COUNT
a = "(Study S016.)\n\nTHE COUNT:"
edits.append(("E13 researchers", a,
    "(Study S016.)" + "\n\n" + body("edit_researchers.txt") + "\n\nTHE COUNT:"))

# E14 researchers count line
edits.append(("E14 count line",
    "THE COUNT: 150 named researchers and three companies — 111\nacross the 30 papers and Fringe F001; 38 named for the studies",
    "THE COUNT: 151 named researchers and three companies — 112\nacross the 31 papers and Fringe F001; 38 named for the studies"))

# E15 checks tally line
edits.append(("E15 checks line",
    "38 checks stand run\n(Papers 006, 007, 008, 009, 010, 011, 012, 013, 014, 015, 016,\n017, 018, 019, 020, 021, 022, 023, 024, 025, 026, 027, 028, 029 and 030, Studies",
    "39 checks stand run\n(Papers 006, 007, 008, 009, 010, 011, 012, 013, 014, 015, 016,\n017, 018, 019, 020, 021, 022, 023, 024, 025, 026, 027, 028, 029, 030 and 031, Studies"))

bad = []
for label, anchor, _ in edits:
    n = src.count(anchor)
    if n != 1:
        bad.append((label, n))
if bad:
    print("PREFLIGHT FAILED:", bad)
    sys.exit(1)
print("preflight: all", len(edits), "anchors occur exactly once")

for label, anchor, repl in edits:
    assert src.count(anchor) == 1, label
    src = src.replace(anchor, repl)
    print("applied", label)

# ---- structural inserts -----------------------------------------------------
SEC_FOUND = ' ("section", """# Foundations — the level-zero layer (charter rule 9)'
assert src.count(SEC_FOUND) == 1
concepts = "".join(tup(norm_scroll(f"c{n}.txt")) for n in range(447, 458))
src = src.replace(SEC_FOUND, concepts + SEC_FOUND)
print("inserted 11 concepts before Foundations section")

SEC_REG = ' ("section", """# The epistemic registry — what this phext holds, and how surely'
assert src.count(SEC_REG) == 1
foundations = "".join(tup(norm_scroll(f"f{n}.txt")) for n in (341, 342, 343))
foundations += tup(norm_scroll("w344.txt"))
src = src.replace(SEC_REG, foundations + SEC_REG)
print("inserted 3 foundations + 1 word before Registry section")

TAIL = 'provenance."""),\n]'
assert src.count(TAIL) == 1
def tupk(kind, text):
    return ' ("' + kind + '", """' + text + '"""),\n'
chapter_seq = [("chapter", "11"), ("scroll", "12"), ("scroll", "13"),
               ("scroll", "14"), ("scroll", "15"), ("scroll", "16"),
               ("section", "21"), ("scroll", "22"), ("section", "31")]
chapters = "".join(tupk(kind, norm_scroll(f"ch49_{s}.txt")) for kind, s in chapter_seq)
src = src.replace(TAIL, 'provenance."""),\n' + chapters + "]")
print("appended 9 chapter-49 scrolls at end of SCROLLS")

BUILDER.write_text(src, encoding="utf-8")
print("builder written:", len(orig), "->", len(src), "chars")
