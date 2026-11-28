#!/usr/bin/env python3
"""Paper 039 integration: anchored edits + structural inserts.
Mirrors integrate_p038.py. No restructure pass (546 < 560 and
Paper 039 < 042, the triggers set at Pass #24). First NETWORK
taking-in: extends cluster AT, founded at Paper 038."""
import sys
BUILDER = "/home/hatch/workspace/research-tracker/build_research_phext.py"
T = "/home/hatch/workspace/thirst-quest/p039/texts/"
T38 = "/home/hatch/workspace/thirst-quest/p038/texts/"
def body(name, base=T):
    with open(base + name, encoding="utf-8") as f:
        return f.read().strip("\n").strip()
src = open(BUILDER, encoding="utf-8").read()
edits = []
edits.append(("E1 narrative title",
    "# World-model narrative — v52 (after Paper 038, 2026-11-24)",
    "# World-model narrative — v53 (after Paper 039, 2026-11-24)"))
a = body("edit_narrative38.txt", T38)
edits.append(("E2 narrative append", a, a + "\n\n" + body("edit_narrative39.txt")))
a = body("edit_srcindex38.txt", T38)
edits.append(("E3 source index", a, a + "\n\n" + body("edit_srcindex39.txt")))
a = body("edit_ledger38.txt", T38)
edits.append(("E4 ledger", a, a + "\n\n" + body("edit_ledger39.txt")))
edits.append(("E5 concept map count",
    "CLUSTERS (536 canonical concepts after Paper 038)",
    "CLUSTERS (546 canonical concepts after Paper 039)"))
a = body("edit_at38.txt", T38)
edits.append(("E6 concept map AT extension", a, a + "\n\n" + body("edit_at39.txt")))
a = body("edit_foundations38.txt", T38)
edits.append(("E7 foundations door", a, a + "\n" + body("edit_foundations39.txt")))
a = "56.1.2; concept 1.2.533. [stated]"
edits.append(("E8 machines", a, a + "\n\n" + body("edit_machines39.txt")))
a = body("edit_tally38.txt", T38)
edits.append(("E9 tally", a, body("edit_tally39.txt")))
a = body("edit_ref38.txt", T38)
edits.append(("E10 reference append", a, a + "\n\n" + body("edit_ref39.txt")))
edits.append(("E11 standoff count",
    "and so on to 56.3.1 — 55 of them",
    "and so on to 57.3.1 — 56 of them"))
a = """NEXT: the next restructuring pass falls due
at Paper 042 or 560 canonical concepts;
questions stand open at Q189."""
edits.append(("E12 path", a, "\n\n" + body("edit_path39.txt")))
a = """same work, which he announced publicly on
its release. No tie to phext or to Will
found, on the same checks. NOVELTY SCORE
(first drawing 2026-11-24; last updated
2026-11-24): True 1, False 0, Unknown 18,
Fiction 0. The opening balance was drawn
first, at (0, 0, 0, 0). The increments are
this filing's own, carried whole: True +1
— the verified internal arithmetic
(56.1.3); Unknown +18 — the fourteen new
concepts standing attributed
(1.2.523-1.2.536) and the four questions
(Q186-Q189). (Paper 038.)"""
edits.append(("E13 researchers", a, a + "\n\n" + body("edit_researchers39.txt")))
edits.append(("E14 count line",
    """THE COUNT: 172 named researchers and three companies — 133
across the 38 papers and Fringe F001; 38 named for the studies""",
    """THE COUNT: 179 named researchers and three companies — 140
across the 39 papers and Fringe F001; 38 named for the studies"""))
edits.append(("E15a checks count", "46 checks stand run", "47 checks stand run"))
edits.append(("E15b checks list",
    "030, 031, 032, 033, 034, 035, 036, 037 and 038, Studies",
    "030, 031, 032, 033, 034, 035, 036, 037, 038 and 039, Studies"))
a = """caught here, and that is a gate the
tracker did not hold before this filing."""
edits.append(("E16 detection", a, a + "\n\n" + body("edit_detection39.txt")))
for name, old, new in edits:
    n = src.count(old)
    if n != 1:
        print(f"FAIL {name}: anchor occurs {n} times"); sys.exit(1)
    src = src.replace(old, new, 1); print(f"ok {name}")
marker = ' ("section", """# Foundations — the level-zero layer (charter rule 9)'
assert src.count(marker) == 1
concepts = "".join(f'    ("scroll", """{body(f"c{n}.txt")}"""),\n' for n in range(537, 547))
src = src.replace(marker, concepts + "   " + marker, 1); print("ok concepts insert")
marker2 = ' ("section", """# The epistemic registry — what this phext holds, and how surely'
assert src.count(marker2) == 1
fnds = f'    ("scroll", """{body("f368.txt")}"""),\n'
src = src.replace(marker2, fnds + "   " + marker2, 1); print("ok foundations insert")
tail_txt = body("ch56_31.txt", T38)
tail = tail_txt + '"""),\n]'
assert src.count(tail) == 1, src.count(tail)
parts = []
for kind, fn in [("chapter", "ch57_11.txt"), ("scroll", "ch57_12.txt"),
                 ("scroll", "ch57_13.txt"), ("scroll", "ch57_14.txt"),
                 ("scroll", "ch57_15.txt"), ("scroll", "ch57_16.txt"),
                 ("section", "ch57_21.txt"), ("scroll", "ch57_22.txt"),
                 ("section", "ch57_31.txt")]:
    parts.append(f'    ("{kind}", """{body(fn)}"""),\n')
src = src.replace(tail, tail_txt + '"""),\n' + "".join(parts) + ']', 1)
print("ok chapter 57 insert")
open(BUILDER, "w", encoding="utf-8").write(src)
print("builder updated")
