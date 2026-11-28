#!/usr/bin/env python3
"""Paper 057 integration: anchored edits + structural inserts.
Mirrors integrate_p056.py line for line, plus E17 (the
restructuring pass log, on integrate_p055.py's pattern —
Pass #35 falls due this pass). The work is OlympiadBench
(He, Luo, Bai, Hu, Thai, Shen, Hu, Han, Huang, Zhang, Liu,
Qi, Liu & Sun, 'OlympiadBench: A Challenging Benchmark for
Promoting AGI with Olympiad-Level Bilingual Multimodal
Scientific Problems', arXiv:2402.14008v2), queue rank 21,
leg 18 of the network walk — the walk's fourth pre-processed
pass: cluster AY extended (its second paper), cluster J
weighed and not joined, no foundation laid, no word coined,
Restructuring Pass #35 in-pass (768 concepts crosses the
760 line). The registry-proof leg is the TLUF solver (Lean
exiled 2026-11-24)."""
import sys
BUILDER = "/home/hatch/workspace/research-tracker/build_research_phext.py"
T = "/home/hatch/workspace/thirst-quest/p057/texts/"
T56 = "/home/hatch/workspace/thirst-quest/p056/texts/"
T55 = "/home/hatch/workspace/thirst-quest/p055/texts/"
T54 = "/home/hatch/workspace/thirst-quest/p054/texts/"
T53 = "/home/hatch/workspace/thirst-quest/p053/texts/"
T52 = "/home/hatch/workspace/thirst-quest/p052/texts/"
def body(name, base=T):
    with open(base + name, encoding="utf-8") as f:
        return f.read().strip("\n").strip()
src = open(BUILDER, encoding="utf-8").read()
edits = []
edits.append(("E1 narrative title",
    "# World-model narrative — v70 (after Paper 056, 2026-11-24)",
    "# World-model narrative — v71 (after Paper 057, 2026-11-25)"))
a = body("edit_narrative56.txt", T56)
edits.append(("E2 narrative append", a, a + "\n\n" + body("edit_narrative57.txt")))
a = body("edit_srcindex56.txt", T56)
edits.append(("E3 source index", a, a + "\n\n" + body("edit_srcindex57.txt")))
a = body("edit_ledger56.txt", T56)
edits.append(("E4 ledger", a, a + "\n\n" + body("edit_ledger57.txt")))
edits.append(("E5 concept map count",
    "CLUSTERS (756 canonical concepts after Paper 056)",
    "CLUSTERS (768 canonical concepts after Paper 057)"))
a = body("edit_ay52.txt", T52)
edits.append(("E6 concept map AY extension", a, a + "\n\n" + body("edit_ay57.txt")))
a = body("edit_foundations56.txt", T56)
edits.append(("E7 foundations door", a, a + "\n" + body("edit_foundations57.txt")))
a56m = body("edit_machines56.txt", T56)
a = a56m[a56m.rfind("Home:"):]
assert a.startswith("Home: 74.1.2; concepts 1.2.749,"), repr(a[:60])
edits.append(("E8 machines", a, a + "\n\n" + body("edit_machines57.txt")))
a = body("edit_tally56.txt", T56)
edits.append(("E9 tally", a, body("edit_tally57.txt")))
a = body("edit_ref56.txt", T56)
edits.append(("E10 reference append", a, a + " " + body("edit_ref57.txt")))
edits.append(("E11 standoff count",
    "and so on to 74.3.1 — 73 of them",
    "and so on to 75.3.1 — 74 of them"))
a56p = body("edit_path56.txt", T56)
a = a56p[a56p.find("NEXT:"):]
assert a.startswith("NEXT: the\nnext restructuring pass falls due") and a.endswith("Q262."), a[:70]
edits.append(("E12 path", a, "\n\n" + body("edit_path57.txt")))
a = body("edit_researchers56.txt", T56).split("\n\n")[-1]
assert a.startswith("PAPER 056 — Yung-Sung Chuang"), a[:60]
edits.append(("E13 researchers", a, a + "\n\n" + body("edit_researchers57.txt")))
edits.append(("E14 count line",
    """THE COUNT: 287 named researchers and five companies — 248
across the 56 papers and Fringe F001; 38 named for the studies""",
    """THE COUNT: 301 named researchers and five companies — 262
across the 57 papers and Fringe F001; 38 named for the studies"""))
edits.append(("E15a checks count", "64 checks stand run", "65 checks stand run"))
edits.append(("E15b checks list",
    "038, 039, 040, 041, 042, 043, 044, 045, 046, 047, 048, 049, 050, 051, 052, 053, 054, 055 and 056, Studies",
    "038, 039, 040, 041, 042, 043, 044, 045, 046, 047, 048, 049, 050, 051, 052, 053, 054, 055, 056 and 057, Studies"))
a = (body("edit_detection52.txt", T52) + "\n\n"
     + body("edit_detection53.txt", T53) + "\n\n"
     + body("edit_detection54.txt", T54) + "\n\n"
     + body("edit_detection55.txt", T55) + "\n\n"
     + body("edit_detection56.txt", T56))
edits.append(("E16 detection", a, a + "\n\n" + body("edit_detection57.txt")))
p34 = body("edit_pass34.txt", T55)
anchor17 = p34[:60]
assert anchor17.startswith("- Pass #34 (2026-11-24; Paper 055"), repr(anchor17)
edits.append(("E17 pass 35 log", anchor17, body("edit_pass35.txt") + "\n" + anchor17))
a = body("edit_drawing56.txt", T56)
edits.append(("E18 drawing", a, body("edit_drawing57.txt") + "\n\n" + a))
for name, old, new in edits:
    n = src.count(old)
    if n != 1:
        print(f"FAIL {name}: anchor occurs {n} times"); sys.exit(1)
    src = src.replace(old, new, 1); print(f"ok {name}")
marker = ' ("section", """# Foundations — the level-zero layer (charter rule 9)'
assert src.count(marker) == 1
concepts = "".join(f'    ("scroll", """{body(f"c{n}.txt")}"""),\n' for n in range(757, 769))
src = src.replace(marker, concepts + "   " + marker, 1); print("ok concepts insert")
tail_txt = body("ch74_31.txt", T56)
tail = tail_txt + '"""),\n]'
assert src.count(tail) == 1, src.count(tail)
parts = []
for kind, fn in [("chapter", "ch75_11.txt"), ("scroll", "ch75_12.txt"),
                 ("scroll", "ch75_13.txt"), ("scroll", "ch75_14.txt"),
                 ("scroll", "ch75_15.txt"), ("scroll", "ch75_16.txt"),
                 ("section", "ch75_21.txt"), ("scroll", "ch75_22.txt"),
                 ("section", "ch75_31.txt")]:
    parts.append(f'    ("{kind}", """{body(fn)}"""),\n')
src = src.replace(tail, tail_txt + '"""),\n' + "".join(parts) + ']', 1)
print("ok chapter 75 insert")
open(BUILDER, "w", encoding="utf-8").write(src)
print("builder updated")
