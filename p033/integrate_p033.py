#!/usr/bin/env python3
"""Paper 033 (Masullo, The Music of the Primes) integration into
build_research_phext.py. Mirrors integrate_p032.py: every replacement
is anchored on a string asserted to occur exactly once in the builder
source BEFORE anything is written. Aborts without writing if any
count != 1."""
import pathlib

TRACKER = pathlib.Path.home() / "workspace/research-tracker"
WORK = pathlib.Path.home() / "workspace/thirst-quest/p033/texts"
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

# E1 narrative title v46 -> v47
edits.append(("E1 narrative title",
    "# World-model narrative — v46 (after Paper 032, 2026-11-20)",
    "# World-model narrative — v47 (after Paper 033, 2026-11-21)"))

# E2 narrative append (after the Paper 032 paragraph)
a = ("the comparator question stands open\n"
     "as Q163. Author check: no evidence.")
edits.append(("E2 narrative append", a, a + "\n\n" + body("edit_narrative33.txt")))

# E3 source index append (after the Paper 032 entry)
a = "Chapter: 1.1.1/1.1.1/50.1.x (synthesis at\n50.2.x)"
edits.append(("E3 source index", a, a + "\n\n" + body("edit_srcindex33.txt")))

# E4 ledger append (end of the Paper 032 ledger entry = end of 1.1.4)
a = ("estimate HOLDS (Paper 032, ~62%, 55-70):\n"
     "🟩🟩🟩🟩🟩🟩🟨⬜⬜⬜. The bar is ledger bookkeeping,\n"
     "not calibration evidence.")
edits.append(("E4 ledger", a, a + "\n\n" + body("edit_ledger33.txt")))

# E5 concept-map header count
edits.append(("E5 concept map header",
    "CLUSTERS (463 canonical concepts after Paper 032)",
    "CLUSTERS (469 canonical concepts after Paper 033)"))

# E6 concept map: AO standoff lines extended + P033 extension appended
a = ("Standoff\n"
     "map for cluster AO (1.2.458-1.2.463):\n"
     "foundations 1.3.345-1.3.346.")
edits.append(("E6 concept map AO", a,
    "Standoff\n"
    "map for cluster AO (1.2.458-1.2.469):\n"
    "foundations 1.3.345-1.3.348." + "\n\n" + body("edit_ao33.txt")))

# E7 foundations door log (1.3.1) — door entries join on a single newline
a = ("zeta function; a Dirichlet character and its\n"
     "L-function.")
edits.append(("E7 foundations door", a, a + "\n" + body("edit_foundations33.txt")))

# E8 machines catalogue: chapter 51 block after the chapter 50 block (1.5.2)
a = "1.2.460, 1.2.463. [synthesis]"
edits.append(("E8 machines ch51", a,
    a + "\n\n" + body("edit_machines33.txt") + "\n\n" + body("edit_machines33_inferred.txt")))

# E9 machines tally replace (1.5.3 area tally text as filed by P032)
a = ("After Paper 032: 168 state machines are held\n"
     "(141 stated, 27 inferred). The filing adds\n"
     "three: the chain of theta lifts (50.1.2,\n"
     "stated in the piece), the Stepanov bootstrap\n"
     "(50.1.2, stated in the piece), and the\n"
     "claim-checking machine (50.2.1, inferred —\n"
     "Emise's drawing, marked [synthesis] at its\n"
     "home).")
edits.append(("E9 machines tally", a, body("edit_tally33.txt")))

# E10 reference area: Paper 033 paragraph after the Paper 032 paragraph (1.5.4)
a = ("a Dirichlet character and its L-function\n"
     "(1.3.346).")
edits.append(("E10 reference P033", a, a + "\n\n" + body("edit_ref33.txt")))

# E11 reference area: standoff count line
edits.append(("E11 standoff count",
    "and so on to 50.3.1 — 49 of them",
    "and so on to 51.3.1 — 50 of them"))

# E12 path: replace the Paper 032 NEXT block with the Paper 033 entry + NEXT
a = ("NEXT: the next restructuring pass falls due\n"
     "at Paper 035 or 500 canonical concepts;\n"
     "questions stand open at Q166.")
edits.append(("E12 path", a, "\n\n" + body("edit_path33.txt")))

# E13 researchers: Masullo entry before THE COUNT
a = "(Paper 032.)\n\nTHE COUNT:"
edits.append(("E13 researchers", a,
    "(Paper 032.)" + "\n\n" + body("edit_researchers33.txt") + "\n\nTHE COUNT:"))

# E14 researchers count line
edits.append(("E14 count line",
    "THE COUNT: 152 named researchers and three companies — 113\n"
    "across the 32 papers and Fringe F001; 38 named for the studies",
    "THE COUNT: 153 named researchers and three companies — 114\n"
    "across the 33 papers and Fringe F001; 38 named for the studies"))

# E15 checks tally line
edits.append(("E15 checks line",
    "40 checks stand run\n"
    "(Papers 006, 007, 008, 009, 010, 011, 012, 013, 014, 015, 016,\n"
    "017, 018, 019, 020, 021, 022, 023, 024, 025, 026, 027, 028, 029,\n"
    "030, 031 and 032, Studies",
    "41 checks stand run\n"
    "(Papers 006, 007, 008, 009, 010, 011, 012, 013, 014, 015, 016,\n"
    "017, 018, 019, 020, 021, 022, 023, 024, 025, 026, 027, 028, 029,\n"
    "030, 031, 032 and 033, Studies"))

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
# Concepts 1.2.464-1.2.469 before the Foundations section marker.
marker = ' ("section", """# Foundations — the level-zero layer (charter rule 9)'
assert src.count(marker) == 1
concepts = "".join(tup(norm_scroll(f"c{n}.txt")) for n in (464, 465, 466, 467, 468, 469))
src = src.replace(marker, concepts + marker, 1)
print("concepts inserted")

# Foundations 1.3.347-1.3.348 before the registry section marker.
marker2 = ' ("section", """# The epistemic registry — what this phext holds, and how surely'
assert src.count(marker2) == 1
founds = "".join(tup(norm_scroll(f"f{n}.txt")) for n in (347, 348))
src = src.replace(marker2, founds + marker2, 1)
print("foundations inserted")

# Chapter 51 scrolls appended at the tail.
tail = 'at 50.2.1, not\nrestated."""),\n]'
assert src.count(tail) == 1, src.count(tail)
adv = [("chapter", "11"), ("scroll", "12"), ("scroll", "13"), ("scroll", "14"),
       ("scroll", "15"), ("scroll", "16"), ("section", "21"), ("scroll", "22"),
       ("section", "31")]
parts = []
for kind, num in adv:
    text = norm_scroll(f"ch51_{num}.txt")
    parts.append(f' ("{kind}", """' + text + '"""),\n')
src = src.replace(tail, 'at 50.2.1, not\nrestated."""),\n' + "".join(parts) + ']', 1)
print("chapter 51 appended")

assert src != orig
BUILDER.write_text(src, encoding="utf-8")
print("builder written", len(src))
