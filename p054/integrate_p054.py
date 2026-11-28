#!/usr/bin/env python3
"""Paper 054 integration: anchored edits + structural inserts.
Mirrors integrate_p053.py. The work is ALW (Zhou, Zhou, Zhang,
Li & Zhang, Findings of ACL 2025), queue rank 18, leg 15 of
the network walk — the walk's first pre-processed pass:
cluster AT extended (its eleventh paper, its first single-
pass member), cluster J weighed and not joined, no foundation
laid, no word coined, no restructuring pass due (732 < 740),
so there is no pass-log edit. One repair beyond the mirror:
integrate_p053.py dropped the detection-list edit (E16) that
integrate_p052.py carried, so Paper 053's detection paragraph
never landed in the builder; E16 here lands both paragraphs.
The registry-proof leg is the TLUF solver (Lean exiled
2026-11-24)."""
import sys
BUILDER = "/home/hatch/workspace/research-tracker/build_research_phext.py"
T = "/home/hatch/workspace/thirst-quest/p054/texts/"
T53 = "/home/hatch/workspace/thirst-quest/p053/texts/"
T52 = "/home/hatch/workspace/thirst-quest/p052/texts/"
def body(name, base=T):
    with open(base + name, encoding="utf-8") as f:
        return f.read().strip("\n").strip()
src = open(BUILDER, encoding="utf-8").read()
edits = []
edits.append(("E1 narrative title",
    "# World-model narrative — v67 (after Paper 053, 2026-11-24)",
    "# World-model narrative — v68 (after Paper 054, 2026-11-24)"))
a = body("edit_narrative53.txt", T53)
edits.append(("E2 narrative append", a, a + "\n\n" + body("edit_narrative54.txt")))
a = body("edit_srcindex53.txt", T53)
edits.append(("E3 source index", a, a + "\n\n" + body("edit_srcindex54.txt")))
a = body("edit_ledger53.txt", T53)
edits.append(("E4 ledger", a, a + "\n\n" + body("edit_ledger54.txt")))
edits.append(("E5 concept map count",
    "CLUSTERS (721 canonical concepts after Paper 053)",
    "CLUSTERS (732 canonical concepts after Paper 054)"))
a = ("Standoff map for the\n"
     "extension (1.2.671-1.2.682): one new\n"
     "foundation laid in Section 3 — RASP-L\n"
     "(1.3.374), the frame's ground; the\n"
     "extension otherwise stands on 1.2.523\n"
     "and 1.2.524.")
edits.append(("E6 concept map AT extension", a, a + "\n\n" + body("edit_at54.txt")))
a = body("edit_foundations53.txt", T53)
edits.append(("E7 foundations door", a, a + "\n" + body("edit_foundations54.txt")))
a53m = body("edit_machines53.txt", T53)
a = a53m[a53m.rfind("Home:"):]
assert a.startswith("Home:\n71.1.2; concepts 1.2.711, 1.2.710."), repr(a)
edits.append(("E8 machines", a, a + "\n\n" + body("edit_machines54.txt")))
a = body("edit_tally53.txt", T53)
edits.append(("E9 tally", a, body("edit_tally54.txt")))
a = body("edit_ref53.txt", T53)
edits.append(("E10 reference append", a, a + " " + body("edit_ref54.txt")))
edits.append(("E11 standoff count",
    "and so on to 71.3.1 — 70 of them",
    "and so on to 72.3.1 — 71 of them"))
a53p = body("edit_path53.txt", T53)
a = a53p[a53p.find("NEXT:"):]
assert a.startswith("NEXT:\nthe next restructuring pass falls due") and a.endswith("Q249."), a[:70]
edits.append(("E12 path", a, "\n\n" + body("edit_path54.txt")))
a = body("edit_researchers53.txt", T53).split("\n\n")[-1]
assert a.startswith("PAPER 053 — Qwen Team"), a[:60]
edits.append(("E13 researchers", a, a + "\n\n" + body("edit_researchers54.txt")))
edits.append(("E14 count line",
    """THE COUNT: 243 named researchers and five companies — 204
across the 53 papers and Fringe F001; 38 named for the studies""",
    """THE COUNT: 248 named researchers and five companies — 209
across the 54 papers and Fringe F001; 38 named for the studies"""))
edits.append(("E15a checks count", "61 checks stand run", "62 checks stand run"))
edits.append(("E15b checks list",
    "038, 039, 040, 041, 042, 043, 044, 045, 046, 047, 048, 049, 050, 051, 052 and 053, Studies",
    "038, 039, 040, 041, 042, 043, 044, 045, 046, 047, 048, 049, 050, 051, 052, 053 and 054, Studies"))
a = body("edit_detection52.txt", T52)
edits.append(("E16 detection (53 paragraph restored + 54)",
    a, a + "\n\n" + body("edit_detection53.txt", T53) + "\n\n" + body("edit_detection54.txt")))
a = body("edit_drawing53.txt", T53)
edits.append(("E18 drawing", a, body("edit_drawing54.txt") + "\n\n" + a))
for name, old, new in edits:
    n = src.count(old)
    if n != 1:
        print(f"FAIL {name}: anchor occurs {n} times"); sys.exit(1)
    src = src.replace(old, new, 1); print(f"ok {name}")
marker = ' ("section", """# Foundations — the level-zero layer (charter rule 9)'
assert src.count(marker) == 1
concepts = "".join(f'    ("scroll", """{body(f"c{n}.txt")}"""),\n' for n in range(722, 733))
src = src.replace(marker, concepts + "   " + marker, 1); print("ok concepts insert")
tail_txt = body("ch71_31.txt", T53)
tail = tail_txt + '"""),\n]'
assert src.count(tail) == 1, src.count(tail)
parts = []
for kind, fn in [("chapter", "ch72_11.txt"), ("scroll", "ch72_12.txt"),
                 ("scroll", "ch72_13.txt"), ("scroll", "ch72_14.txt"),
                 ("scroll", "ch72_15.txt"), ("scroll", "ch72_16.txt"),
                 ("section", "ch72_21.txt"), ("scroll", "ch72_22.txt"),
                 ("section", "ch72_31.txt")]:
    parts.append(f'    ("{kind}", """{body(fn)}"""),\n')
src = src.replace(tail, tail_txt + '"""),\n' + "".join(parts) + ']', 1)
print("ok chapter 72 insert")
open(BUILDER, "w", encoding="utf-8").write(src)
print("builder updated")
