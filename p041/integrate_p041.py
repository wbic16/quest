#!/usr/bin/env python3
"""Paper 041 integration: anchored edits + structural inserts.
Mirrors integrate_p040.py. Will-posted taking-in (Datadog blog +
companion paper arXiv:2611.23282): founds cluster AU. No
restructure pass falls due (574 < 580; Paper 041 < 045)."""
import sys
BUILDER = "/home/hatch/workspace/research-tracker/build_research_phext.py"
T = "/home/hatch/workspace/thirst-quest/p041/texts/"
T40 = "/home/hatch/workspace/thirst-quest/p040/texts/"
def body(name, base=T):
    with open(base + name, encoding="utf-8") as f:
        return f.read().strip("\n").strip()
src = open(BUILDER, encoding="utf-8").read()
edits = []
edits.append(("E1 narrative title",
    "# World-model narrative — v54 (after Paper 040, 2026-11-24)",
    "# World-model narrative — v55 (after Paper 041, 2026-11-24)"))
a = body("edit_narrative40.txt", T40)
edits.append(("E2 narrative append", a, a + "\n\n" + body("edit_narrative41.txt")))
a = body("edit_srcindex40.txt", T40)
edits.append(("E3 source index", a, a + "\n\n" + body("edit_srcindex41.txt")))
a = body("edit_ledger40.txt", T40)
edits.append(("E4 ledger", a, a + "\n\n" + body("edit_ledger41.txt")))
edits.append(("E5 concept map count",
    "CLUSTERS (560 canonical concepts after Paper 040)",
    "CLUSTERS (574 canonical concepts after Paper 041)"))
a = body("edit_at40.txt", T40)
edits.append(("E6 concept map AU founding", a, a + "\n\n" + body("edit_au41.txt")))
a = body("edit_foundations40.txt", T40)
edits.append(("E7 foundations door", a, a + "\n" + body("edit_foundations41.txt")))
a = "58.1.2; concept 1.2.558. [stated]"
edits.append(("E8 machines", a, a + "\n\n" + body("edit_machines41.txt")))
a = body("edit_tally40.txt", T40)
edits.append(("E9 tally", a, body("edit_tally41.txt")))
a = body("edit_ref40.txt", T40)
edits.append(("E10 reference append", a, a + " " + body("edit_ref41.txt")))
edits.append(("E11 standoff count",
    "and so on to 58.3.1 — 57 of them",
    "and so on to 59.3.1 — 58 of them"))
a = """NEXT: the next restructuring pass falls due
at Paper 045 or 580 canonical concepts;
questions stand open at Q197."""
edits.append(("E12 path", a, "\n\n" + body("edit_path41.txt")))
a = body("edit_researchers40.txt", T40).split("\n\n")[-1]
assert a.startswith("PAPER 040 — Qiang Liu"), a[:60]
edits.append(("E13 researchers", a, a + "\n\n" + body("edit_researchers41.txt")))
edits.append(("E14 count line",
    """THE COUNT: 184 named researchers and three companies — 145
across the 40 papers and Fringe F001; 38 named for the studies""",
    """THE COUNT: 185 named researchers and three companies — 146
across the 41 papers and Fringe F001; 38 named for the studies"""))
edits.append(("E15a checks count", "48 checks stand run", "49 checks stand run"))
edits.append(("E15b checks list",
    "038, 039 and 040, Studies",
    "038, 039, 040 and 041, Studies"))
a = body("edit_detection40.txt", T40)
edits.append(("E16 detection", a, a + "\n\n" + body("edit_detection41.txt")))
for name, old, new in edits:
    n = src.count(old)
    if n != 1:
        print(f"FAIL {name}: anchor occurs {n} times"); sys.exit(1)
    src = src.replace(old, new, 1); print(f"ok {name}")
marker = ' ("section", """# Foundations — the level-zero layer (charter rule 9)'
assert src.count(marker) == 1
concepts = "".join(f'    ("scroll", """{body(f"c{n}.txt")}"""),\n' for n in range(561, 575))
src = src.replace(marker, concepts + "   " + marker, 1); print("ok concepts insert")
marker2 = ' ("section", """# The epistemic registry — what this phext holds, and how surely'
assert src.count(marker2) == 1
fnds = f'    ("scroll", """{body("f370.txt")}"""),\n'
src = src.replace(marker2, fnds + "   " + marker2, 1); print("ok foundations insert")
tail_txt = body("ch58_31.txt", T40)
tail = tail_txt + '"""),\n]'
assert src.count(tail) == 1, src.count(tail)
parts = []
for kind, fn in [("chapter", "ch59_11.txt"), ("scroll", "ch59_12.txt"),
                 ("scroll", "ch59_13.txt"), ("scroll", "ch59_14.txt"),
                 ("scroll", "ch59_15.txt"), ("scroll", "ch59_16.txt"),
                 ("section", "ch59_21.txt"), ("scroll", "ch59_22.txt"),
                 ("section", "ch59_31.txt")]:
    parts.append(f'    ("{kind}", """{body(fn)}"""),\n')
src = src.replace(tail, tail_txt + '"""),\n' + "".join(parts) + ']', 1)
print("ok chapter 59 insert")
open(BUILDER, "w", encoding="utf-8").write(src)
print("builder updated")
