#!/usr/bin/env python3
"""Paper 040 integration: anchored edits + structural inserts.
Mirrors integrate_p039.py. Second NETWORK taking-in: extends
cluster AT, founded at Paper 038. Restructuring Pass #25 fires
(560 canonical concepts, the line set at Pass #24). The same pass
writes the owed Chapter 50 addendum at 50.1.7 (the tightened step
for 1.2.460, Will's ruling of 2026-11-21; the build leg's clean
completion of 2026-11-23 recorded)."""
import sys
BUILDER = "/home/hatch/workspace/research-tracker/build_research_phext.py"
T = "/home/hatch/workspace/thirst-quest/p040/texts/"
T39 = "/home/hatch/workspace/thirst-quest/p039/texts/"
def body(name, base=T):
    with open(base + name, encoding="utf-8") as f:
        return f.read().strip("\n").strip()
src = open(BUILDER, encoding="utf-8").read()
edits = []
edits.append(("E1 narrative title",
    "# World-model narrative — v53 (after Paper 039, 2026-11-24)",
    "# World-model narrative — v54 (after Paper 040, 2026-11-24)"))
a = body("edit_narrative39.txt", T39)
edits.append(("E2 narrative append", a, a + "\n\n" + body("edit_narrative40.txt")))
a = body("edit_srcindex39.txt", T39)
edits.append(("E3 source index", a, a + "\n\n" + body("edit_srcindex40.txt")))
a = body("edit_ledger39.txt", T39)
edits.append(("E4 ledger", a, a + "\n\n" + body("edit_ledger40.txt")))
edits.append(("E5 concept map count",
    "CLUSTERS (546 canonical concepts after Paper 039)",
    "CLUSTERS (560 canonical concepts after Paper 040)"))
a = body("edit_at39.txt", T39)
edits.append(("E6 concept map AT extension", a, a + "\n\n" + body("edit_at40.txt")))
a = body("edit_foundations39.txt", T39)
edits.append(("E7 foundations door", a, a + "\n" + body("edit_foundations40.txt")))
a = "57.1.2; concept 1.2.544. [stated]"
edits.append(("E8 machines", a, a + "\n\n" + body("edit_machines40.txt")))
a = body("edit_tally39.txt", T39)
edits.append(("E9 tally", a, body("edit_tally40.txt")))
a = body("edit_ref39.txt", T39)
edits.append(("E10 reference append", a, a + " " + body("edit_ref40.txt")))
edits.append(("E11 standoff count",
    "and so on to 57.3.1 — 56 of them",
    "and so on to 58.3.1 — 57 of them"))
a = """NEXT: the next restructuring pass falls due
at Paper 042 or 560 canonical concepts;
questions stand open at Q193."""
edits.append(("E12 path", a, "\n\n" + body("edit_path40.txt")))
a = body("edit_researchers39.txt", T39).split("\n\n")[-1]
assert a.startswith("PAPER 039 — Yuexian Zou"), a[:60]
edits.append(("E13 researchers", a, a + "\n\n" + body("edit_researchers40.txt")))
edits.append(("E14 count line",
    """THE COUNT: 179 named researchers and three companies — 140
across the 39 papers and Fringe F001; 38 named for the studies""",
    """THE COUNT: 184 named researchers and three companies — 145
across the 40 papers and Fringe F001; 38 named for the studies"""))
edits.append(("E15a checks count", "47 checks stand run", "48 checks stand run"))
edits.append(("E15b checks list",
    "030, 031, 032, 033, 034, 035, 036, 037, 038 and 039, Studies",
    "030, 031, 032, 033, 034, 035, 036, 037, 038, 039 and 040, Studies"))
a = body("edit_detection39.txt", T39)
edits.append(("E16 detection", a, a + "\n\n" + body("edit_detection40.txt")))
a = "- Pass #24 (2026-11-24; Paper 037 filing;"
edits.append(("E17 pass 25 log", a, body("edit_pass25.txt") + "\n" + a))
for name, old, new in edits:
    n = src.count(old)
    if n != 1:
        print(f"FAIL {name}: anchor occurs {n} times"); sys.exit(1)
    src = src.replace(old, new, 1); print(f"ok {name}")
marker = ' ("section", """# Foundations — the level-zero layer (charter rule 9)'
assert src.count(marker) == 1
concepts = "".join(f'    ("scroll", """{body(f"c{n}.txt")}"""),\n' for n in range(547, 561))
src = src.replace(marker, concepts + "   " + marker, 1); print("ok concepts insert")
marker2 = ' ("section", """# The epistemic registry — what this phext holds, and how surely'
assert src.count(marker2) == 1
fnds = f'    ("scroll", """{body("f369.txt")}"""),\n'
src = src.replace(marker2, fnds + "   " + marker2, 1); print("ok foundations insert")
marker50 = ' ("section", """\n\n# Paper 032 — synthesis: the claim that prices itself [synthesis]'
assert src.count(marker50) == 1, src.count(marker50)
add50 = f'    ("scroll", """{body("ch50_add.txt")}"""),\n'
src = src.replace(marker50, add50 + "   " + marker50, 1); print("ok chapter 50 addendum insert")
tail_txt = body("ch57_31.txt", T39)
tail = tail_txt + '"""),\n]'
assert src.count(tail) == 1, src.count(tail)
parts = []
for kind, fn in [("chapter", "ch58_11.txt"), ("scroll", "ch58_12.txt"),
                 ("scroll", "ch58_13.txt"), ("scroll", "ch58_14.txt"),
                 ("scroll", "ch58_15.txt"), ("scroll", "ch58_16.txt"),
                 ("section", "ch58_21.txt"), ("scroll", "ch58_22.txt"),
                 ("section", "ch58_31.txt")]:
    parts.append(f'    ("{kind}", """{body(fn)}"""),\n')
src = src.replace(tail, tail_txt + '"""),\n' + "".join(parts) + ']', 1)
print("ok chapter 58 insert")
open(BUILDER, "w", encoding="utf-8").write(src)
print("builder updated")
