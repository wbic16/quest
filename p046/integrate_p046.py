#!/usr/bin/env python3
"""Paper 046 integration: anchored edits + structural inserts.
Mirrors integrate_p045.py exactly. Seventh NETWORK taking-in
(queue rank 11, cited by Chapter 56): cluster AT extended, its
seventh paper. No foundation laid, no restructuring pass fires
(634 concepts, short of the 640 line; Paper 046 short of Paper
054). The registry-proof leg is the TLUF solver (Lean exiled
2026-11-24)."""
import sys
BUILDER = "/home/hatch/workspace/research-tracker/build_research_phext.py"
T = "/home/hatch/workspace/thirst-quest/p046/texts/"
T45 = "/home/hatch/workspace/thirst-quest/p045/texts/"
def body(name, base=T):
    with open(base + name, encoding="utf-8") as f:
        return f.read().strip("\n").strip()
src = open(BUILDER, encoding="utf-8").read()
edits = []
edits.append(("E1 narrative title",
    "# World-model narrative — v59 (after Paper 045, 2026-11-24)",
    "# World-model narrative — v60 (after Paper 046, 2026-11-24)"))
a = body("edit_narrative45.txt", T45)
edits.append(("E2 narrative append", a, a + "\n\n" + body("edit_narrative46.txt")))
a = body("edit_srcindex45.txt", T45)
edits.append(("E3 source index", a, a + "\n\n" + body("edit_srcindex46.txt")))
a = body("edit_ledger45.txt", T45)
edits.append(("E4 ledger", a, a + "\n\n" + body("edit_ledger46.txt")))
edits.append(("E5 concept map count",
    "CLUSTERS (622 canonical concepts after Paper 045)",
    "CLUSTERS (634 canonical concepts after Paper 046)"))
a = """the extension stands on
1.3.36 and 1.3.371."""
edits.append(("E6 concept map AT extension", a, a + "\n\n" + body("edit_at46.txt")))
a = body("edit_foundations45.txt", T45)
edits.append(("E7 foundations door", a, a + "\n" + body("edit_foundations46.txt")))
a = """Home: 63.1.2; concepts 1.2.612,
1.2.617. [stated]"""
edits.append(("E8 machines", a, a + "\n\n" + body("edit_machines46.txt")))
a = body("edit_tally45.txt", T45)
edits.append(("E9 tally", a, body("edit_tally46.txt")))
a = body("edit_ref45.txt", T45)
edits.append(("E10 reference append", a, a + " " + body("edit_ref46.txt")))
edits.append(("E11 standoff count",
    "and so on to 63.3.1 — 62 of them",
    "and so on to 64.3.1 — 63 of them"))
a = """NEXT: the next restructuring pass falls
due at Paper 054 or 640 canonical
concepts; questions stand open at Q217."""
edits.append(("E12 path", a, "\n\n" + body("edit_path46.txt")))
a = body("edit_researchers45.txt", T45).split("\n\n")[-1]
assert a.startswith("PAPER 045 — Lianhui Qin"), a[:60]
edits.append(("E13 researchers", a, a + "\n\n" + body("edit_researchers46.txt")))
edits.append(("E14 count line",
    """THE COUNT: 217 named researchers and three companies — 178
across the 45 papers and Fringe F001; 38 named for the studies""",
    """THE COUNT: 219 named researchers and three companies — 180
across the 46 papers and Fringe F001; 38 named for the studies"""))
edits.append(("E15a checks count", "53 checks stand run", "54 checks stand run"))
edits.append(("E15b checks list",
    "038, 039, 040, 041, 042, 043, 044 and 045, Studies",
    "038, 039, 040, 041, 042, 043, 044, 045 and 046, Studies"))
a = body("edit_detection45.txt", T45)
edits.append(("E16 detection", a, a + "\n\n" + body("edit_detection46.txt")))
for name, old, new in edits:
    n = src.count(old)
    if n != 1:
        print(f"FAIL {name}: anchor occurs {n} times"); sys.exit(1)
    src = src.replace(old, new, 1); print(f"ok {name}")
marker = ' ("section", """# Foundations — the level-zero layer (charter rule 9)'
assert src.count(marker) == 1
concepts = "".join(f'    ("scroll", """{body(f"c{n}.txt")}"""),\n' for n in range(623, 635))
src = src.replace(marker, concepts + "   " + marker, 1); print("ok concepts insert")
tail_txt = body("ch63_31.txt", T45)
tail = tail_txt + '"""),\n]'
assert src.count(tail) == 1, src.count(tail)
parts = []
for kind, fn in [("chapter", "ch64_11.txt"), ("scroll", "ch64_12.txt"),
                 ("scroll", "ch64_13.txt"), ("scroll", "ch64_14.txt"),
                 ("scroll", "ch64_15.txt"), ("scroll", "ch64_16.txt"),
                 ("section", "ch64_21.txt"), ("scroll", "ch64_22.txt"),
                 ("section", "ch64_31.txt")]:
    parts.append(f'    ("{kind}", """{body(fn)}"""),\n')
src = src.replace(tail, tail_txt + '"""),\n' + "".join(parts) + ']', 1)
print("ok chapter 64 insert")
open(BUILDER, "w", encoding="utf-8").write(src)
print("builder updated")
