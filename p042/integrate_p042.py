#!/usr/bin/env python3
"""Paper 042 integration: anchored edits + structural inserts.
Mirrors integrate_p041.py. Third NETWORK taking-in (queue rank 7,
cited by Chapter 56): extends cluster AT a third time.
Restructuring Pass #26 fires (587 canonical concepts, across the
580 line set at Pass #25). No foundation, no defined word.
The Lean re-proof leg does NOT run in this pass: Lean was exiled
by Will's ruling of 2026-11-24 mid-pass."""
import sys
BUILDER = "/home/hatch/workspace/research-tracker/build_research_phext.py"
T = "/home/hatch/workspace/thirst-quest/p042/texts/"
T41 = "/home/hatch/workspace/thirst-quest/p041/texts/"
T40 = "/home/hatch/workspace/thirst-quest/p040/texts/"
def body(name, base=T):
    with open(base + name, encoding="utf-8") as f:
        return f.read().strip("\n").strip()
src = open(BUILDER, encoding="utf-8").read()
edits = []
edits.append(("E1 narrative title",
    "# World-model narrative — v55 (after Paper 041, 2026-11-24)",
    "# World-model narrative — v56 (after Paper 042, 2026-11-24)"))
a = body("edit_narrative41.txt", T41)
edits.append(("E2 narrative append", a, a + "\n\n" + body("edit_narrative42.txt")))
a = body("edit_srcindex41.txt", T41)
edits.append(("E3 source index", a, a + "\n\n" + body("edit_srcindex42.txt")))
a = body("edit_ledger41.txt", T41)
edits.append(("E4 ledger", a, a + "\n\n" + body("edit_ledger42.txt")))
edits.append(("E5 concept map count",
    "CLUSTERS (574 canonical concepts after Paper 041)",
    "CLUSTERS (587 canonical concepts after Paper 042)"))
a = """Standoff map for the extension
(1.2.547-1.2.560): foundation 1.3.369."""
edits.append(("E6 concept map AT extension 3", a, a + "\n\n" + body("edit_at42.txt")))
a = body("edit_foundations41.txt", T41)
edits.append(("E7 foundations door", a, a + "\n" + body("edit_foundations42.txt")))
a = "1.2.564, 1.2.574. [stated]"
edits.append(("E8 machines", a, a + "\n\n" + body("edit_machines42.txt")))
a = body("edit_tally41.txt", T41)
edits.append(("E9 tally", a, body("edit_tally42.txt")))
a = body("edit_ref41.txt", T41)
edits.append(("E10 reference append", a, a + " " + body("edit_ref42.txt")))
edits.append(("E11 standoff count",
    "and so on to 59.3.1 — 58 of them",
    "and so on to 60.3.1 — 59 of them"))
a = """NEXT: the next restructuring pass falls due
at Paper 045 or 580 canonical concepts;
questions stand open at Q201."""
edits.append(("E12 path", a, "\n\n" + body("edit_path42.txt")))
a = body("edit_researchers41.txt", T41).split("\n\n")[-1]
assert a.startswith("PAPER 041 — Alperen Keles"), a[:60]
edits.append(("E13 researchers", a, a + "\n\n" + body("edit_researchers42.txt")))
edits.append(("E14 count line",
    """THE COUNT: 185 named researchers and three companies — 146
across the 41 papers and Fringe F001; 38 named for the studies""",
    """THE COUNT: 204 named researchers and three companies — 165
across the 42 papers and Fringe F001; 38 named for the studies"""))
edits.append(("E15a checks count", "49 checks stand run", "50 checks stand run"))
edits.append(("E15b checks list",
    "038, 039, 040 and 041, Studies",
    "038, 039, 040, 041 and 042, Studies"))
a = body("edit_detection41.txt", T41)
edits.append(("E16 detection", a, a + "\n\n" + body("edit_detection42.txt")))
a = "- Pass #25 (2026-11-24; Paper 040 filing;"
edits.append(("E17 pass 26 log", a, body("edit_pass26.txt") + "\n" + a))
for name, old, new in edits:
    n = src.count(old)
    if n != 1:
        print(f"FAIL {name}: anchor occurs {n} times"); sys.exit(1)
    src = src.replace(old, new, 1); print(f"ok {name}")
marker = ' ("section", """# Foundations — the level-zero layer (charter rule 9)'
assert src.count(marker) == 1
concepts = "".join(f'    ("scroll", """{body(f"c{n}.txt")}"""),\n' for n in range(575, 588))
src = src.replace(marker, concepts + "   " + marker, 1); print("ok concepts insert")
tail_txt = body("ch59_31.txt", T41)
tail = tail_txt + '"""),\n]'
assert src.count(tail) == 1, src.count(tail)
parts = []
for kind, fn in [("chapter", "ch60_11.txt"), ("scroll", "ch60_12.txt"),
                 ("scroll", "ch60_13.txt"), ("scroll", "ch60_14.txt"),
                 ("scroll", "ch60_15.txt"), ("scroll", "ch60_16.txt"),
                 ("section", "ch60_21.txt"), ("scroll", "ch60_22.txt"),
                 ("section", "ch60_31.txt")]:
    parts.append(f'    ("{kind}", """{body(fn)}"""),\n')
src = src.replace(tail, tail_txt + '"""),\n' + "".join(parts) + ']', 1)
print("ok chapter 60 insert")
open(BUILDER, "w", encoding="utf-8").write(src)
print("builder updated")
