#!/usr/bin/env python3
"""Paper 036 integration: anchored edits + structural inserts.
Mirrors integrate_p035.py. No restructure pass fires at Paper 036."""
import sys
BUILDER = "/home/hatch/workspace/research-tracker/build_research_phext.py"
T = "/home/hatch/workspace/thirst-quest/p036/texts/"
def body(name):
    with open(T + name, encoding="utf-8") as f:
        return f.read().strip("\n").strip()
src = open(BUILDER, encoding="utf-8").read()
edits = []
edits.append(("E1 narrative title",
    "# World-model narrative — v49 (after Paper 035, 2026-11-23)",
    "# World-model narrative — v50 (after Paper 036, 2026-11-24)"))
a = "is drawn at 52.2.1. Author check:\nno evidence."
edits.append(("E2 narrative append", a, a + "\n\n" + body("edit_narrative36.txt")))
# narrative actually ends with ch53 paragraph; p035 appended after ch52 anchor because ch53 text was inserted there? Verify: p035 E2 anchor was ch52 tail and edit_narrative35 followed it in builder (found above). The narrative's ch53 paragraph IS edit_narrative35, appended after that anchor. So for 036 append after edit_narrative35 body.
edits.pop()
a2 = body("../../p035/texts/edit_narrative35.txt")
edits.append(("E2 narrative append", a2, a2 + "\n\n" + body("edit_narrative36.txt")))
a = body("../../p035/texts/edit_srcindex35.txt")
edits.append(("E3 source index", a, a + "\n\n" + body("edit_srcindex36.txt")))
a = """The estimate HOLDS (Paper 035,
~62%, 55-70): 🟩🟩🟩🟩🟩🟩🟨🟨⬜⬜ (prior, Paper
034: ~62%, 55-70: 🟩🟩🟩🟩🟩🟩🟨🟨⬜⬜). The bar
is ledger bookkeeping, not calibration
evidence."""
edits.append(("E4 ledger", a, a + "\n\n" + body("edit_ledger36.txt")))
edits.append(("E5 concept map count",
    "CLUSTERS (494 canonical concepts after Paper 035)",
    "CLUSTERS (508 canonical concepts after Paper 036)"))
a = """cluster AQ (1.2.481-1.2.494): foundations
1.3.351-1.3.354, defined word 1.3.355."""
edits.append(("E6 concept map AR", a, a + "\n\n" + body("edit_ar36.txt")))
a = body("../../p035/texts/edit_foundations35.txt")
edits.append(("E7 foundations door", a, a + "\n" + body("edit_foundations36.txt")))
a = "Home: 53.1.2; concept 1.2.491. [stated]"
edits.append(("E8 machines", a, a + "\n\n" + body("edit_machines36.txt")))
a = body("../../p035/texts/edit_tally35.txt")
edits.append(("E9 tally", a, body("edit_tally36.txt")))
a = body("../../p035/texts/edit_ref35.txt")
edits.append(("E10 reference append", a, a + "\n\n" + body("edit_ref36.txt")))
edits.append(("E11 standoff count",
    "and so on to 53.3.1 — 52 of them",
    "and so on to 54.3.1 — 53 of them"))
a = """NEXT: the next restructuring pass falls due
at Paper 040 or 520 canonical concepts;
questions stand open at Q179."""
edits.append(("E12 path", a, "\n\n" + body("edit_path36.txt")))
a = """and the four questions
(Q176-Q179). (Paper 035.)"""
edits.append(("E13 researchers", a, a + "\n\n" + body("edit_researchers36.txt")))
edits.append(("E14 count line",
    """THE COUNT: 160 named researchers and three companies — 121
across the 35 papers and Fringe F001; 38 named for the studies""",
    """THE COUNT: 162 named researchers and three companies — 123
across the 36 papers and Fringe F001; 38 named for the studies"""))
edits.append(("E15a checks count", "43 checks stand run", "44 checks stand run"))
edits.append(("E15b checks list",
    "030, 031, 032, 033, 034 and 035, Studies",
    "030, 031, 032, 033, 034, 035 and 036, Studies"))
for name, old, new in edits:
    n = src.count(old)
    if n != 1:
        print(f"FAIL {name}: anchor occurs {n} times"); sys.exit(1)
    src = src.replace(old, new, 1); print(f"ok {name}")
marker = ' ("section", """# Foundations — the level-zero layer (charter rule 9)'
assert src.count(marker) == 1
concepts = "".join(f'    ("scroll", """{body(f"c{n}.txt")}"""),\n' for n in range(495, 509))
src = src.replace(marker, concepts + "   " + marker, 1); print("ok concepts insert")
marker2 = ' ("section", """# The epistemic registry — what this phext holds, and how surely'
assert src.count(marker2) == 1
fnds = "".join(f'    ("scroll", """{body(f"f{n}.txt")}"""),\n' for n in (356, 357, 358, 359))
fnds += f'    ("scroll", """{body("w360.txt")}"""),\n'
src = src.replace(marker2, fnds + "   " + marker2, 1); print("ok foundations insert")
# chapter tail anchor: last chapter 53 scroll ending — find the tail used in p035 script analog: it appended after 52 tail; now tail is end of ch53_31 body + '"),\n]'
tail_txt = body("../../p035/texts/ch53_31.txt")
tail = tail_txt + '"""),\n]'
assert src.count(tail) == 1, src.count(tail)
parts = []
for kind, fn in [("chapter", "ch54_11.txt"), ("scroll", "ch54_12.txt"),
                 ("scroll", "ch54_13.txt"), ("scroll", "ch54_14.txt"),
                 ("scroll", "ch54_15.txt"), ("scroll", "ch54_16.txt"),
                 ("section", "ch54_21.txt"), ("scroll", "ch54_22.txt"),
                 ("section", "ch54_31.txt")]:
    parts.append(f'    ("{kind}", """{body(fn)}"""),\n')
src = src.replace(tail, tail_txt + '"""),\n' + "".join(parts) + ']', 1)
print("ok chapter 54 insert")
open(BUILDER, "w", encoding="utf-8").write(src)
print("builder updated")
