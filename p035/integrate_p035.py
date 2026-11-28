#!/usr/bin/env python3
"""Paper 035 integration: anchored edits + structural inserts into
build_research_phext.py. Every anchor must occur exactly once.
Mirrors integrate_p034.py, plus the Restructure Pass #23 log entry."""
import sys

BUILDER = "/home/hatch/workspace/research-tracker/build_research_phext.py"
T = "/home/hatch/workspace/thirst-quest/p035/texts/"

def body(name):
    with open(T + name, encoding="utf-8") as f:
        return f.read().strip("\n").strip()

src = open(BUILDER, encoding="utf-8").read()

edits = []

# E1 narrative title
edits.append(("E1 narrative title",
    "# World-model narrative — v48 (after Paper 034, 2026-11-21)",
    "# World-model narrative — v49 (after Paper 035, 2026-11-23)"))

# E2 narrative append
a = """is drawn at 52.2.1. Author check:
no evidence."""
edits.append(("E2 narrative append", a, a + "\n\n" + body("edit_narrative35.txt")))

# E3 source index
a = """Chapter:
1.1.1/1.1.1/52.1.x (synthesis at 52.2.x)"""
edits.append(("E3 source index", a, a + "\n\n" + body("edit_srcindex35.txt")))

# E4 ledger
a = """The estimate HOLDS (Paper 034,
~75%, 68-82): 🟩🟩🟩🟩🟩🟩🟩🟨⬜⬜ (prior, Paper 033:
~75%, 68-82: 🟩🟩🟩🟩🟩🟩🟩🟨⬜⬜). The bar is ledger
bookkeeping, not calibration evidence."""
edits.append(("E4 ledger", a, a + "\n\n" + body("edit_ledger35.txt")))

# E5 concept-map header count
edits.append(("E5 concept map count",
    "CLUSTERS (480 canonical concepts after Paper 034)",
    "CLUSTERS (494 canonical concepts after Paper 035)"))

# E6a concept map: Pass #23 log entry, newest first
a = "- Pass #22 (2026-11-20; Paper 032 filing):"
edits.append(("E6a pass 23 log", a, body("edit_pass23.txt") + "\n\n" + a))

# E6b concept map AQ entry, after cluster AP
a = """between stating and running). Standoff map
for cluster AP (1.2.470-1.2.480):
foundations 1.3.349-1.3.350."""
edits.append(("E6b concept map AQ", a, a + "\n\n" + body("edit_aq35.txt")))

# E7 foundations door
a = """foundations 1.3.349-1.3.350 — a query
template and an instance; the source, the
builder, and the target."""
edits.append(("E7 foundations door", a, a + "\n" + body("edit_foundations35.txt")))

# E8 machines area: append Chapter 53 after M7 of Chapter 52
a = """unchecked judgment. Home: 52.2.1; concepts
1.2.477, 1.2.471. [synthesis]"""
edits.append(("E8 machines", a, a + "\n\n" + body("edit_machines35.txt")))

# E9 tally replacement (machines count log, in 1.5.3)
a = """After Paper 034: 178 state machines are held
(149 stated, 29 inferred). The filing adds
seven: the gated-use loop (52.1.2, stated in
the piece), the building of an entry
(52.1.2, stated in the piece), the serving
of a request (52.1.2, stated in the piece),
the context stack (52.1.2, stated in the
piece), the making of the target (52.1.2,
stated in the piece), the threefold testing
pipeline (52.1.2, stated in the piece), and
the life of a cache (52.2.1, inferred —
Emise's drawing, marked [synthesis] at its
home)."""
edits.append(("E9 tally", a, body("edit_tally35.txt")))

# E10 reference area append
a = """instance (1.3.349), and the source, the
builder, and the target (1.3.350).
Paper 023 coined five:"""
edits.append(("E10 reference append", a, """instance (1.3.349), and the source, the
builder, and the target (1.3.350).""" + "\n\n" + body("edit_ref35.txt") + """
Paper 023 coined five:"""))

# E11 standoff count
edits.append(("E11 standoff count",
    "and so on to 52.3.1 — 51 of them",
    "and so on to 53.3.1 — 52 of them"))

# E12 path
a = """NEXT: the next restructuring pass falls due
at Paper 035 or 500 canonical concepts;
questions stand open at Q175."""
edits.append(("E12 path", a, "\n\n" + body("edit_path35.txt")))

# E13 researchers entries
a = """and the five questions (Q171-Q175). (Paper
034.)

THE COUNT:"""
edits.append(("E13 researchers", a,
    "and the five questions (Q171-Q175). (Paper\n034.)" + "\n\n" + body("edit_researchers35.txt") + "\n\nTHE COUNT:"))

# E14 count line
edits.append(("E14 count line",
    """THE COUNT: 158 named researchers and three companies — 119
across the 34 papers and Fringe F001; 38 named for the studies""",
    """THE COUNT: 160 named researchers and three companies — 121
across the 35 papers and Fringe F001; 38 named for the studies"""))

# E15 checks line
edits.append(("E15a checks count", "42 checks stand run", "43 checks stand run"))
edits.append(("E15b checks list",
    "030, 031, 032, 033 and 034, Studies",
    "030, 031, 032, 033, 034 and 035, Studies"))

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
    for n in range(481, 495))
src = src.replace(marker, concepts + "   " + marker, 1)
print("ok concepts insert")

marker2 = ' ("section", """# The epistemic registry — what this phext holds, and how surely'
assert src.count(marker2) == 1
fnds = "".join(
    f'    ("scroll", """{body(f"f{n}.txt")}"""),\n'
    for n in (351, 352, 353, 354))
fnds += f'    ("scroll", """{body("w355.txt")}"""),\n'
src = src.replace(marker2, fnds + "   " + marker2, 1)
print("ok foundations insert")

tail = 'them at 52.1.5, not restated."""),\n]'
assert src.count(tail) == 1
parts = []
for kind, fn in [("chapter", "ch53_11.txt"), ("scroll", "ch53_12.txt"),
                 ("scroll", "ch53_13.txt"), ("scroll", "ch53_14.txt"),
                 ("scroll", "ch53_15.txt"), ("scroll", "ch53_16.txt"),
                 ("section", "ch53_21.txt"), ("scroll", "ch53_22.txt"),
                 ("section", "ch53_31.txt")]:
    parts.append(f'    ("{kind}", """{body(fn)}"""),\n')
src = src.replace(tail, 'them at 52.1.5, not restated."""),\n' + "".join(parts) + ']', 1)
print("ok chapter 53 insert")

open(BUILDER, "w", encoding="utf-8").write(src)
print("builder updated")
