#!/usr/bin/env python3
"""Paper 034 integration: anchored edits + structural inserts into
build_research_phext.py. Every anchor must occur exactly once."""
import sys

BUILDER = "/home/hatch/workspace/research-tracker/build_research_phext.py"
T = "/home/hatch/workspace/thirst-quest/p034/texts/"

def body(name):
    with open(T + name, encoding="utf-8") as f:
        return f.read().strip("\n").strip()

src = open(BUILDER, encoding="utf-8").read()

edits = []

# E1 narrative title
edits.append(("E1 narrative title",
    "# World-model narrative — v47 (after Paper 033, 2026-11-21)",
    "# World-model narrative — v48 (after Paper 034, 2026-11-21)"))

# E2 narrative append
a = """the two witnesses do not meet. Author check:
no evidence."""
edits.append(("E2 narrative append", a, a + "\n\n" + body("edit_narrative34.txt")))

# E3 source index
a = """Chapter: 1.1.1/1.1.1/51.1.x
(synthesis at 51.2.x)"""
edits.append(("E3 source index", a, a + "\n\n" + body("edit_srcindex34.txt")))

# E4 ledger
a = """55-70: 🟩🟩🟩🟩🟩🟩🟨⬜⬜⬜). The bar is ledger
bookkeeping, not calibration evidence."""
edits.append(("E4 ledger", a, a + "\n\n" + body("edit_ledger34.txt")))

# E5 concept-map header count
edits.append(("E5 concept map count",
    "CLUSTERS (469 canonical concepts after Paper 033)",
    "CLUSTERS (480 canonical concepts after Paper 034)"))

# E6 concept map AP entry
a = """Standoff map for the extension
(1.2.464-1.2.469): foundations
1.3.347-1.3.348, beside 1.3.345-1.3.346."""
edits.append(("E6 concept map AP", a, a + "\n\n" + body("edit_ap34.txt")))

# E7 foundations door
a = """group; a Hecke character and its L-function."""
edits.append(("E7 foundations door", a, a + "\n" + body("edit_foundations34.txt")))

# E8 machines area
a = """Home: 51.2.1; concepts 1.2.465,
1.2.464. [synthesis]"""
edits.append(("E8 machines", a, a + "\n\n" + body("edit_machines34.txt") + "\n\n" + body("edit_machines34_inferred.txt")))

# E9 tally replacement
a = """After Paper 033: 171 state machines are held
(143 stated, 28 inferred). The filing adds
three: the trace-formula machine (51.1.2,
stated in the draft), the step-by-step
degeneration (51.1.2, stated in the draft),
and the vetting machine for a human draft
(51.2.1, inferred — Emise's drawing, marked
[synthesis] at its home)."""
edits.append(("E9 tally", a, body("edit_tally34.txt")))

# E10 reference area append
a = """Hecke character and its L-function (1.3.348).
Paper 023 coined five:"""
edits.append(("E10 reference append", a, """Hecke character and its L-function (1.3.348).""" + "\n\n" + body("edit_ref34.txt") + """
Paper 023 coined five:"""))

# E11 standoff count
edits.append(("E11 standoff count",
    "and so on to 51.3.1 — 50 of them",
    "and so on to 52.3.1 — 51 of them"))

# E12 path
a = """NEXT: the next restructuring pass falls due
at Paper 035 or 500 canonical concepts;
questions stand open at Q170."""
edits.append(("E12 path", a, "\n\n" + body("edit_path34.txt")))

# E13 researchers entries
a = """(Paper 033.)

THE COUNT:"""
edits.append(("E13 researchers", a, "(Paper 033.)" + "\n\n" + body("edit_researchers34.txt") + "\n\nTHE COUNT:"))

# E14 count line
edits.append(("E14 count line",
    """THE COUNT: 153 named researchers and three companies — 114
across the 33 papers and Fringe F001; 38 named for the studies""",
    """THE COUNT: 158 named researchers and three companies — 119
across the 34 papers and Fringe F001; 38 named for the studies"""))

# E15 checks line
edits.append(("E15a checks count", "41 checks stand run", "42 checks stand run"))
edits.append(("E15b checks list",
    "030, 031, 032 and 033, Studies",
    "030, 031, 032, 033 and 034, Studies"))

for name, old, new in edits:
    n = src.count(old)
    if n != 1:
        print(f"FAIL {name}: anchor occurs {n} times")
        sys.exit(1)
    src = src.replace(old, new, 1)
    print(f"ok {name}")

# --- structural inserts ---
marker = ' ("section", """# Foundations — the level-zero layer (charter rule 9)'
assert src.count(marker) == 1
concepts = "".join(
    f'    ("scroll", """{body(f"c{n}.txt")}"""),\n'
    for n in range(470, 481))
src = src.replace(marker, concepts + "   " + marker, 1)
print("ok concepts insert")

marker2 = ' ("section", """# The epistemic registry — what this phext holds, and how surely'
assert src.count(marker2) == 1
fnds = "".join(
    f'    ("scroll", """{body(f"f{n}.txt")}"""),\n'
    for n in (349, 350))
src = src.replace(marker2, fnds + "   " + marker2, 1)
print("ok foundations insert")

tail = 'against them at 51.1.5, not restated."""),\n]'
assert src.count(tail) == 1
parts = []
for kind, fn in [("chapter", "ch52_11.txt"), ("scroll", "ch52_12.txt"),
                 ("scroll", "ch52_13.txt"), ("scroll", "ch52_14.txt"),
                 ("scroll", "ch52_15.txt"), ("scroll", "ch52_16.txt"),
                 ("section", "ch52_21.txt"), ("scroll", "ch52_22.txt"),
                 ("section", "ch52_31.txt")]:
    parts.append(f'    ("{kind}", """{body(fn)}"""),\n')
src = src.replace(tail, 'against them at 51.1.5, not restated."""),\n' + "".join(parts) + ']', 1)
print("ok chapter 52 insert")

open(BUILDER, "w", encoding="utf-8").write(src)
print("builder updated")
