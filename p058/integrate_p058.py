#!/usr/bin/env python3
"""Paper 058 integration: anchored edits + structural inserts.
Mirrors integrate_p057.py line for line, minus E17 (no
restructuring pass falls due this pass — Pass #35 closed at
Paper 057; the next falls due at Paper 060 or 780 canonical
concepts, and this filing lands on 775). The work is
HuggingFaceH4, 'AIME 2024' — the benchmark artifact for the
2024 American Invitational Mathematics Examination
(huggingface.co/datasets/HuggingFaceH4/aime_2024, repo HEAD
2fe88a2f), queue rank 22, leg 19 of the network walk — the
walk's fifth pre-processed pass: cluster AY extended (its
third paper; the country's first year pair), cluster J
weighed and not joined, no foundation laid, no word coined.
The registry-proof leg is the TLUF solver (Lean exiled
2026-11-24)."""
import sys
BUILDER = "/home/hatch/workspace/research-tracker/build_research_phext.py"
T = "/home/hatch/workspace/thirst-quest/p058/texts/"
T57 = "/home/hatch/workspace/thirst-quest/p057/texts/"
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
    "# World-model narrative — v71 (after Paper 057, 2026-11-25)",
    "# World-model narrative — v72 (after Paper 058, 2026-11-25)"))
a = body("edit_narrative57.txt", T57)
edits.append(("E2 narrative append", a, a + "\n\n" + body("edit_narrative58.txt")))
a = body("edit_srcindex57.txt", T57)
edits.append(("E3 source index", a, a + "\n\n" + body("edit_srcindex58.txt")))
a = body("edit_ledger57.txt", T57)
edits.append(("E4 ledger", a, a + "\n\n" + body("edit_ledger58.txt")))
edits.append(("E5 concept map count",
    "CLUSTERS (768 canonical concepts after Paper 057)",
    "CLUSTERS (775 canonical concepts after Paper 058)"))
a = body("edit_ay52.txt", T52) + "\n\n" + body("edit_ay57.txt", T57)
edits.append(("E6 concept map AY extension", a, a + "\n\n" + body("edit_ay58.txt")))
a = body("edit_foundations57.txt", T57)
edits.append(("E7 foundations door", a, a + "\n" + body("edit_foundations58.txt")))
a57m = body("edit_machines57.txt", T57)
a = a57m[a57m.rfind("Home:"):]
assert a.startswith("Home: 75.1.2; concepts 1.2.757,"), repr(a[:60])
edits.append(("E8 machines", a, a + "\n\n" + body("edit_machines58.txt")))
a = body("edit_tally57.txt", T57)
edits.append(("E9 tally", a, body("edit_tally58.txt")))
a = body("edit_ref57.txt", T57)
edits.append(("E10 reference append", a, a + " " + body("edit_ref58.txt")))
edits.append(("E11 standoff count",
    "and so on to 75.3.1 — 74 of them",
    "and so on to 76.3.1 — 75 of them"))
a57p = body("edit_path57.txt", T57)
a = a57p[a57p.find("NEXT:"):]
assert a.startswith("NEXT: the\nnext restructuring pass falls due") and a.endswith("Q266."), a[:70]
edits.append(("E12 path", a, "\n\n" + body("edit_path58.txt")))
a57r = body("edit_researchers57.txt", T57)
a = a57r[a57r.rfind("Maosong Sun stands at 1.5.6"):]
assert a.startswith("Maosong Sun stands at 1.5.6") and a.endswith("archive."), a[:60]
edits.append(("E13 researchers", a, a + "\n\n" + body("edit_researchers58.txt")))
edits.append(("E14 count line",
    """THE COUNT: 301 named researchers and five companies — 262
across the 57 papers and Fringe F001; 38 named for the studies""",
    """THE COUNT: 301 named researchers and six companies — 262
across the 58 papers and Fringe F001; 38 named for the studies"""))
edits.append(("E15a checks count", "65 checks stand run", "66 checks stand run"))
edits.append(("E15b checks list",
    "038, 039, 040, 041, 042, 043, 044, 045, 046, 047, 048, 049, 050, 051, 052, 053, 054, 055, 056 and 057, Studies",
    "038, 039, 040, 041, 042, 043, 044, 045, 046, 047, 048, 049, 050, 051, 052, 053, 054, 055, 056, 057 and 058, Studies"))
a = (body("edit_detection52.txt", T52) + "\n\n"
     + body("edit_detection53.txt", T53) + "\n\n"
     + body("edit_detection54.txt", T54) + "\n\n"
     + body("edit_detection55.txt", T55) + "\n\n"
     + body("edit_detection56.txt", T56) + "\n\n"
     + body("edit_detection57.txt", T57))
edits.append(("E16 detection", a, a + "\n\n" + body("edit_detection58.txt")))
a = body("edit_drawing57.txt", T57)
edits.append(("E18 drawing", a, body("edit_drawing58.txt") + "\n\n" + a))
for name, old, new in edits:
    n = src.count(old)
    if n != 1:
        print(f"FAIL {name}: anchor occurs {n} times"); sys.exit(1)
    src = src.replace(old, new, 1); print(f"ok {name}")
marker = ' ("section", """# Foundations — the level-zero layer (charter rule 9)'
assert src.count(marker) == 1
concepts = "".join(f'    ("scroll", """{body(f"c{n}.txt")}"""),\n' for n in range(769, 776))
src = src.replace(marker, concepts + "   " + marker, 1); print("ok concepts insert")
tail_txt = body("ch75_31.txt", T57)
tail = tail_txt + '"""),\n]'
assert src.count(tail) == 1, src.count(tail)
parts = []
for kind, fn in [("chapter", "ch76_11.txt"), ("scroll", "ch76_12.txt"),
                 ("scroll", "ch76_13.txt"), ("scroll", "ch76_14.txt"),
                 ("scroll", "ch76_15.txt"), ("scroll", "ch76_16.txt"),
                 ("section", "ch76_21.txt"), ("scroll", "ch76_22.txt"),
                 ("section", "ch76_31.txt")]:
    parts.append(f'    ("{kind}", """{body(fn)}"""),\n')
src = src.replace(tail, tail_txt + '"""),\n' + "".join(parts) + ']', 1)
print("ok chapter 76 insert")
open(BUILDER, "w", encoding="utf-8").write(src)
print("builder updated")
