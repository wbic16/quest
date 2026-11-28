#!/usr/bin/env python3
"""Paper 044 integration: anchored edits + structural inserts.
Mirrors integrate_p043.py (plus the pass-log edit and foundation
insert of integrate_p040.py). Fifth NETWORK taking-in (queue
rank 9, cited by Chapter 56): extends cluster AT a fifth time.
Restructuring Pass #27 fires (610 canonical concepts, the
600-concept line set at Pass #26). One foundation laid: the
Kullback-Leibler divergence (1.3.371). The registry-proof leg
is the TLUF solver (Lean exiled 2026-11-24)."""
import sys
BUILDER = "/home/hatch/workspace/research-tracker/build_research_phext.py"
T = "/home/hatch/workspace/thirst-quest/p044/texts/"
T43 = "/home/hatch/workspace/thirst-quest/p043/texts/"
def body(name, base=T):
    with open(base + name, encoding="utf-8") as f:
        return f.read().strip("\n").strip()
src = open(BUILDER, encoding="utf-8").read()
edits = []
edits.append(("E1 narrative title",
    "# World-model narrative — v57 (after Paper 043, 2026-11-24)",
    "# World-model narrative — v58 (after Paper 044, 2026-11-24)"))
a = body("edit_narrative43.txt", T43)
edits.append(("E2 narrative append", a, a + "\n\n" + body("edit_narrative44.txt")))
a = body("edit_srcindex43.txt", T43)
edits.append(("E3 source index", a, a + "\n\n" + body("edit_srcindex44.txt")))
a = body("edit_ledger43.txt", T43)
edits.append(("E4 ledger", a, a + "\n\n" + body("edit_ledger44.txt")))
edits.append(("E5 concept map count",
    "CLUSTERS (599 canonical concepts after Paper 043)",
    "CLUSTERS (610 canonical concepts after Paper 044)"))
a = """Standoff map for the
extension (1.2.588-1.2.599): no new
foundation; the extension stands on
1.3.36 and 1.3.92."""
edits.append(("E6 concept map AT extension 5", a, a + "\n\n" + body("edit_at44.txt")))
a = body("edit_foundations43.txt", T43)
edits.append(("E7 foundations door", a, a + "\n" + body("edit_foundations44.txt")))
a = """Home: 61.1.2; concepts 1.2.590, 1.2.591.
[stated]"""
edits.append(("E8 machines", a, a + "\n\n" + body("edit_machines44.txt")))
a = body("edit_tally43.txt", T43)
edits.append(("E9 tally", a, body("edit_tally44.txt")))
a = body("edit_ref43.txt", T43)
edits.append(("E10 reference append", a, a + " " + body("edit_ref44.txt")))
edits.append(("E11 standoff count",
    "and so on to 61.3.1 — 60 of them",
    "and so on to 62.3.1 — 61 of them"))
a = """NEXT: the next restructuring pass falls due
at Paper 048 or 600 canonical concepts;
questions stand open at Q209."""
edits.append(("E12 path", a, "\n\n" + body("edit_path44.txt")))
a = body("edit_researchers43.txt", T43).split("\n\n")[-1]
assert a.startswith("PAPER 043 — Kangwook Lee"), a[:60]
edits.append(("E13 researchers", a, a + "\n\n" + body("edit_researchers44.txt")))
edits.append(("E14 count line",
    """THE COUNT: 207 named researchers and three companies — 168
across the 43 papers and Fringe F001; 38 named for the studies""",
    """THE COUNT: 210 named researchers and three companies — 171
across the 44 papers and Fringe F001; 38 named for the studies"""))
edits.append(("E15a checks count", "51 checks stand run", "52 checks stand run"))
edits.append(("E15b checks list",
    "038, 039, 040, 041, 042 and 043, Studies",
    "038, 039, 040, 041, 042, 043 and 044, Studies"))
a = body("edit_detection43.txt", T43)
edits.append(("E16 detection", a, a + "\n\n" + body("edit_detection44.txt")))
a = "- Pass #26 (2026-11-24; Paper 042 filing;"
edits.append(("E17 pass 27 log", a, body("edit_pass27.txt") + "\n" + a))
for name, old, new in edits:
    n = src.count(old)
    if n != 1:
        print(f"FAIL {name}: anchor occurs {n} times"); sys.exit(1)
    src = src.replace(old, new, 1); print(f"ok {name}")
marker = ' ("section", """# Foundations — the level-zero layer (charter rule 9)'
assert src.count(marker) == 1
concepts = "".join(f'    ("scroll", """{body(f"c{n}.txt")}"""),\n' for n in range(600, 611))
src = src.replace(marker, concepts + "   " + marker, 1); print("ok concepts insert")
marker2 = ' ("section", """# The epistemic registry — what this phext holds, and how surely'
assert src.count(marker2) == 1
fnds = f'    ("scroll", """{body("f371.txt")}"""),\n'
src = src.replace(marker2, fnds + "   " + marker2, 1); print("ok foundations insert")
tail_txt = body("ch61_31.txt", T43)
tail = tail_txt + '"""),\n]'
assert src.count(tail) == 1, src.count(tail)
parts = []
for kind, fn in [("chapter", "ch62_11.txt"), ("scroll", "ch62_12.txt"),
                 ("scroll", "ch62_13.txt"), ("scroll", "ch62_14.txt"),
                 ("scroll", "ch62_15.txt"), ("scroll", "ch62_16.txt"),
                 ("section", "ch62_21.txt"), ("scroll", "ch62_22.txt"),
                 ("section", "ch62_31.txt")]:
    parts.append(f'    ("{kind}", """{body(fn)}"""),\n')
src = src.replace(tail, tail_txt + '"""),\n' + "".join(parts) + ']', 1)
print("ok chapter 62 insert")
open(BUILDER, "w", encoding="utf-8").write(src)
print("builder updated")
