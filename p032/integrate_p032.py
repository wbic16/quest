#!/usr/bin/env python3
"""Paper 032 (Alpöge Riemann remark) integration into build_research_phext.py.

Mirrors integrate_p031.py: every replacement is anchored on a string
asserted to occur exactly once in the builder source BEFORE anything is
written (the S016 scramble lesson). Aborts without writing if any
count != 1.
"""
import pathlib

TRACKER = pathlib.Path.home() / "workspace/research-tracker"
WORK = pathlib.Path.home() / "workspace/thirst-quest/p032/texts"
BUILDER = TRACKER / "build_research_phext.py"

src = BUILDER.read_text(encoding="utf-8")
orig = src


def rd(name):
    return (WORK / name).read_text(encoding="utf-8")


def norm_scroll(name):
    return "\n\n" + rd(name).strip()


def body(name):
    return rd(name).strip()


def tup(text):
    return ' ("scroll", """' + text + '"""),\n'


edits = []  # (label, anchor, replacement)

# E1 narrative title v45 -> v46
edits.append(("E1 narrative title",
    "# World-model narrative — v45 (after Paper 031, 2026-11-20)",
    "# World-model narrative — v46 (after Paper 032, 2026-11-20)"))

# E2 narrative append (after the Paper 031 paragraph)
a = ("are analogies of shape, and the axis\n"
     "judgment, written at filing, is no axis.")
edits.append(("E2 narrative append", a, a + "\n\n" + body("edit_narrative32.txt")))

# E3 source index append (after the Paper 031 entry)
a = "Chapter: 1.1.1/1.1.1/49.1.x\n(synthesis at 49.2.x)"
edits.append(("E3 source index", a, a + "\n\n" + body("edit_srcindex32.txt")))

# E4 ledger append (end of the Paper 031 ledger entry = end of 1.1.4)
a = ("Paper 031, ~62%, 55-70):\n"
     "🟩🟩🟩🟩🟩🟩🟨⬜⬜⬜. The bar is ledger\n"
     "bookkeeping, not calibration evidence.")
edits.append(("E4 ledger", a, a + "\n\n" + body("edit_ledger32.txt")))

# E5 concept-map header count
edits.append(("E5 concept map header",
    "CLUSTERS (457 canonical concepts after Paper 031)",
    "CLUSTERS (463 canonical concepts after Paper 032)"))

# E6a concept map: Pass #22 entry prepended before the Pass #21 entry
a = "- Pass #21 (2026-11-20; Study S016"
edits.append(("E6a pass 22", a, body("edit_pass22.txt") + "\n\n" + a))

# E6b concept map: AO addendum after AN's standoff lines
a = ("Standoff map for cluster AN\n"
     "(1.2.447-1.2.457): foundations\n"
     "1.3.341-1.3.343; defined word 1.3.344.")
edits.append(("E6b concept map AO", a, a + "\n\n" + body("edit_ao_addendum.txt")))

# E7 foundations door log (1.3.1) — door entries join on a single newline
a = ("cross-entropy — and the\n"
     "defined word 1.3.344: payload.")
edits.append(("E7 foundations door", a, a + "\n" + body("edit_foundations32.txt")))

# E8 machines catalogue: chapter 50 block after the chapter 49 block (1.5.2)
a = "Home: 49.2.1; concept 1.2.448. [synthesis]"
edits.append(("E8 machines ch50", a,
    a + "\n\n" + body("edit_machines32.txt") + "\n\n" + body("edit_machines32_inferred.txt")))

# E9 machines tally replace (1.5.3)
a = ("After Paper 031: 165 state machines are held\n"
     "(139 stated, 26 inferred). The filing adds\n"
     "three: the shared predict-code-learn loop\n"
     "(49.1.2, stated in the piece), the expansion\n"
     "of a shared prior (49.1.2, stated in the\n"
     "piece), and the two-bin accounting (49.2.1,\n"
     "inferred — Emise's drawing, marked [synthesis]\n"
     "at its home).")
edits.append(("E9 machines tally", a, body("edit_tally32.txt")))

# E10 reference area: Paper 032 paragraph after the Paper 031 paragraph (1.5.4)
a = ("Paper 031 coined one: the word payload\n"
     "(1.3.344), in the compression sense — the\n"
     "compressed data alone, apart from the decoder\n"
     "and weights that travel with it. Its\n"
     "foundations are three: lossless compression\n"
     "(1.3.341), arithmetic coding (1.3.342), and\n"
     "cross-entropy (1.3.343).")
edits.append(("E10 reference P032", a, a + "\n\n" + body("edit_ref32.txt")))

# E11 reference area: standoff count line
edits.append(("E11 standoff count",
    "and so on to 49.3.1 — 48 of them",
    "and so on to 50.3.1 — 49 of them"))

# E12 path: replace the Paper 031 NEXT block with the Paper 032 entry + NEXT
a = ("NEXT: the next\n"
     "restructuring pass falls due at Paper 035 or\n"
     "460 canonical concepts; questions stand open\n"
     "at Q162.")
edits.append(("E12 path", a, "\n\n" + body("edit_path32.txt")))

# E13 researchers: Alpöge entry before THE COUNT
a = "(Paper 031.)\n\nTHE COUNT:"
edits.append(("E13 researchers", a,
    "(Paper 031.)" + "\n\n" + body("edit_researchers32.txt") + "\n\nTHE COUNT:"))

# E14 researchers count line
edits.append(("E14 count line",
    "THE COUNT: 151 named researchers and three companies — 112\n"
    "across the 31 papers and Fringe F001; 38 named for the studies",
    "THE COUNT: 152 named researchers and three companies — 113\n"
    "across the 32 papers and Fringe F001; 38 named for the studies"))

# E15 checks tally line
edits.append(("E15 checks line",
    "39 checks stand run\n"
    "(Papers 006, 007, 008, 009, 010, 011, 012, 013, 014, 015, 016,\n"
    "017, 018, 019, 020, 021, 022, 023, 024, 025, 026, 027, 028, 029, 030 and 031, Studies",
    "40 checks stand run\n"
    "(Papers 006, 007, 008, 009, 010, 011, 012, 013, 014, 015, 016,\n"
    "017, 018, 019, 020, 021, 022, 023, 024, 025, 026, 027, 028, 029,\n"
    "030, 031 and 032, Studies"))

bad = []
for label, anchor, _ in edits:
    n = src.count(anchor)
    if n != 1:
        bad.append((label, n))
if bad:
    raise SystemExit(f"ANCHOR FAILURES (nothing written): {bad}")

for label, anchor, repl in edits:
    src = src.replace(anchor, repl, 1)
    print("applied", label)

# ---- structural inserts ----------------------------------------------------
# Concepts 1.2.458-1.2.463 before the Foundations section marker.
marker = ' ("section", """# Foundations — the level-zero layer (charter rule 9)'
assert src.count(marker) == 1
concepts = "".join(tup(norm_scroll(f"c{n}.txt")) for n in (458, 459, 460, 461, 462, 463))
src = src.replace(marker, concepts + marker, 1)
print("concepts inserted")

# Foundations 1.3.345-1.3.346 before the registry section marker.
marker2 = ' ("section", """# The epistemic registry — what this phext holds, and how surely'
assert src.count(marker2) == 1
founds = "".join(tup(norm_scroll(f"f{n}.txt")) for n in (345, 346))
src = src.replace(marker2, founds + marker2, 1)
print("foundations inserted")

# Chapter 50 scrolls appended at the tail.
tail = '49.1.1."""),\n]'
assert src.count(tail) == 1
adv = [("chapter", "11"), ("scroll", "12"), ("scroll", "13"), ("scroll", "14"),
       ("scroll", "15"), ("scroll", "16"), ("section", "21"), ("scroll", "22"),
       ("section", "31")]
parts = []
for kind, num in adv:
    text = norm_scroll(f"ch50_{num}.txt")
    parts.append(f' ("{kind}", """' + text + '"""),\n')
src = src.replace(tail, '49.1.1."""),\n' + "".join(parts) + ']', 1)
print("chapter 50 appended")

assert src != orig
BUILDER.write_text(src, encoding="utf-8")
print("builder written", len(src))
