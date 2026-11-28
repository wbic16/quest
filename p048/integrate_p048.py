#!/usr/bin/env python3
"""Paper 048 integration: anchored edits + structural inserts.
Mirrors integrate_p047.py exactly, minus its E17 (no
restructuring pass fires: 658 concepts stands short of the 660
line set at Pass #29, and the paper trigger, Paper 057, is not
reached). Tenth NETWORK taking-in (queue rank 13, cited by
Chapter 56): cluster AT extended, its ninth paper — the
trajectory's substrate, pretrained at scale. No foundation
laid, no word coined. The registry-proof leg is the TLUF
solver (Lean exiled 2026-11-24)."""
import sys
BUILDER = "/home/hatch/workspace/research-tracker/build_research_phext.py"
T = "/home/hatch/workspace/thirst-quest/p048/texts/"
T47 = "/home/hatch/workspace/thirst-quest/p047/texts/"
def body(name, base=T):
    with open(base + name, encoding="utf-8") as f:
        return f.read().strip("\n").strip()
src = open(BUILDER, encoding="utf-8").read()
edits = []
edits.append(("E1 narrative title",
    "# World-model narrative — v61 (after Paper 047, 2026-11-24)",
    "# World-model narrative — v62 (after Paper 048, 2026-11-24)"))
a = body("edit_narrative47.txt", T47)
edits.append(("E2 narrative append", a, a + "\n\n" + body("edit_narrative48.txt")))
a = body("edit_srcindex47.txt", T47)
edits.append(("E3 source index", a, a + "\n\n" + body("edit_srcindex48.txt")))
a = body("edit_ledger47.txt", T47)
edits.append(("E4 ledger", a, a + "\n\n" + body("edit_ledger48.txt")))
edits.append(("E5 concept map count",
    "CLUSTERS (646 canonical concepts after Paper 047)",
    "CLUSTERS (658 canonical concepts after Paper 048)"))
a = """Standoff map
for the extension (1.2.635-1.2.646):
no new foundation; the extension
stands on 1.3.371."""
edits.append(("E6 concept map AT extension", a, a + "\n\n" + body("edit_at48.txt")))
a = body("edit_foundations47.txt", T47)
edits.append(("E7 foundations door", a, a + "\n" + body("edit_foundations48.txt")))
a = """Home: 65.1.2;
concepts 1.2.636, 1.2.640. [stated]"""
edits.append(("E8 machines", a, a + "\n\n" + body("edit_machines48.txt")))
a = body("edit_tally47.txt", T47)
edits.append(("E9 tally", a, body("edit_tally48.txt")))
a = body("edit_ref47.txt", T47)
edits.append(("E10 reference append", a, a + " " + body("edit_ref48.txt")))
edits.append(("E11 standoff count",
    "and so on to 65.3.1 — 64 of them",
    "and so on to 66.3.1 — 65 of them"))
a = """NEXT: the next
restructuring pass falls due at Paper
057 or 660 canonical concepts;
questions stand open at Q225."""
edits.append(("E12 path", a, "\n\n" + body("edit_path48.txt")))
a = body("edit_researchers47.txt", T47).split("\n\n")[-1]
assert a.startswith("PAPER 047 — Esin Tureci"), a[:60]
edits.append(("E13 researchers", a, a + "\n\n" + body("edit_researchers48.txt")))
edits.append(("E14 count line",
    """THE COUNT: 221 named researchers and three companies — 182
across the 47 papers and Fringe F001; 38 named for the studies""",
    """THE COUNT: 230 named researchers and three companies — 191
across the 48 papers and Fringe F001; 38 named for the studies"""))
edits.append(("E15a checks count", "55 checks stand run", "56 checks stand run"))
edits.append(("E15b checks list",
    "038, 039, 040, 041, 042, 043, 044, 045, 046 and 047, Studies",
    "038, 039, 040, 041, 042, 043, 044, 045, 046, 047 and 048, Studies"))
a = body("edit_detection47.txt", T47)
edits.append(("E16 detection", a, a + "\n\n" + body("edit_detection48.txt")))
for name, old, new in edits:
    n = src.count(old)
    if n != 1:
        print(f"FAIL {name}: anchor occurs {n} times"); sys.exit(1)
    src = src.replace(old, new, 1); print(f"ok {name}")
marker = ' ("section", """# Foundations — the level-zero layer (charter rule 9)'
assert src.count(marker) == 1
concepts = "".join(f'    ("scroll", """{body(f"c{n}.txt")}"""),\n' for n in range(647, 659))
src = src.replace(marker, concepts + "   " + marker, 1); print("ok concepts insert")
tail_txt = body("ch65_31.txt", T47)
tail = tail_txt + '"""),\n]'
assert src.count(tail) == 1, src.count(tail)
parts = []
for kind, fn in [("chapter", "ch66_11.txt"), ("scroll", "ch66_12.txt"),
                 ("scroll", "ch66_13.txt"), ("scroll", "ch66_14.txt"),
                 ("scroll", "ch66_15.txt"), ("scroll", "ch66_16.txt"),
                 ("section", "ch66_21.txt"), ("scroll", "ch66_22.txt"),
                 ("section", "ch66_31.txt")]:
    parts.append(f'    ("{kind}", """{body(fn)}"""),\n')
src = src.replace(tail, tail_txt + '"""),\n' + "".join(parts) + ']', 1)
print("ok chapter 66 insert")
open(BUILDER, "w", encoding="utf-8").write(src)
print("builder updated")
