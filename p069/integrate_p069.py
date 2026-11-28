#!/usr/bin/env python3
"""Paper 069 integration: anchored edits + structural inserts.
Mirrors integrate_p068.py line for line, minus the held-concept
revision machinery (this paper revises no held concept) and plus
one in-place update of a returning researcher's novelty vector
(Ruixiang Zhang, whose 1.5.6 entry and score line stand from
Paper 038; the line is located by its entry header, never
hand-copied). The work is Ting Chen, Ruixiang Zhang & Geoffrey
Hinton, 'Analog Bits: Generating Discrete Data using Diffusion
Models with Self-Conditioning' (arXiv:2208.04202v2, submitted
2022-08-08, revised 2023-03-01; v2 the version of record; ICLR
2023), queue rank 33, leg 30 of the network walk -- a
pre-processed pass: cluster AV extended (its fourth paper; the
trajectory loaded with discrete cargo spelled in analog bits,
and given a memory of its own previous estimate), AT kinship
recorded for the appendix's self-guidance device only, cluster
J weighed and not joined (the conditioning signal is the judged
object's own previous estimate, spent as steering; the work's
one threshold reads the finished sample rather than judging
it), one foundation laid (1.3.381, the bit). No restructuring
falls due (Pass #39 set the next trigger at Paper 075 or 860
canonical concepts; this filing leaves 853). The registry-proof
leg is the TLUF solver (Lean exiled 2026-11-24)."""
import sys
BUILDER = "/home/hatch/workspace/research-tracker/build_research_phext.py"
T = "/home/hatch/workspace/thirst-quest/p069/texts/"
T68 = "/home/hatch/workspace/thirst-quest/p068/texts/"
T67 = "/home/hatch/workspace/thirst-quest/p067/texts/"
T66 = "/home/hatch/workspace/thirst-quest/p066/texts/"
T65 = "/home/hatch/workspace/thirst-quest/p065/texts/"
T64 = "/home/hatch/workspace/thirst-quest/p064/texts/"
T63 = "/home/hatch/workspace/thirst-quest/p063/texts/"
T62 = "/home/hatch/workspace/thirst-quest/p062/texts/"
T61 = "/home/hatch/workspace/thirst-quest/p061/texts/"
T60 = "/home/hatch/workspace/thirst-quest/p060/texts/"
T59 = "/home/hatch/workspace/thirst-quest/p059/texts/"
T58 = "/home/hatch/workspace/thirst-quest/p058/texts/"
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
    "# World-model narrative — v82 (after Paper 068, 2026-11-25)",
    "# World-model narrative — v83 (after Paper 069, 2026-11-25)"))
a = body("edit_narrative68.txt", T68)
edits.append(("E2 narrative append", a, a + "\n\n" + body("edit_narrative69.txt")))
a = body("edit_srcindex68.txt", T68)
edits.append(("E3 source index", a, a + "\n\n" + body("edit_srcindex69.txt")))
a = body("edit_ledger68.txt", T68)
edits.append(("E4 ledger", a, a + "\n\n" + body("edit_ledger69.txt")))
edits.append(("E5 concept map count",
    "CLUSTERS (848 canonical concepts after Paper 068)",
    "CLUSTERS (853 canonical concepts after Paper 069)"))
a = body("edit_av68.txt", T68)
tail_av = a[a.index("Standoff map for the extension of\ncluster AV (1.2.844-1.2.848):"):]
assert tail_av.startswith("Standoff map for the extension of\ncluster AV (1.2.844-1.2.848):"), repr(tail_av[:60])
assert src.count(tail_av) == 1, src.count(tail_av)
edits.append(("E6 concept map AV extension", tail_av, tail_av + "\n\n" + body("edit_av69.txt")))
a = body("edit_foundations68.txt", T68)
edits.append(("E7 foundations door", a, a + "\n" + body("edit_foundations69.txt")))
a68m = body("edit_machines68.txt", T68)
a = a68m[a68m.rfind("Home:"):]
assert a.startswith("Home: 86.1.2; concepts 1.2.800,"), repr(a[:60])
edits.append(("E8 machines", a, a + "\n\n" + body("edit_machines69.txt")))
a = body("edit_tally68.txt", T68)
edits.append(("E9 tally", a, body("edit_tally69.txt")))
a = body("edit_ref68.txt", T68)
edits.append(("E10 reference append", a, a + " " + body("edit_ref69.txt")))
edits.append(("E11 standoff count",
    "and so on to 86.3.1 — 85 of them",
    "and so on to 87.3.1 — 86 of them"))
a = ("NEXT: the next restructuring\n"
     "pass falls due at Paper 075 or\n"
     "860 canonical concepts; questions\n"
     "stand open at Q310.")
assert src.count(a) == 1, src.count(a)
edits.append(("E12 path", a, "\n\n" + body("edit_path69.txt")))
a = ("The author\n"
     "check (#76, 86.1.6) finds no\n"
     "evidence of use without naming for\n"
     "either.")
assert src.count(a) == 1, src.count(a)
edits.append(("E13 researchers", a, a + "\n\n" + body("edit_researchers69.txt")))
edits.append(("E14 count line",
    """THE COUNT: 367 named researchers and six companies — 328
across the 68 papers and Fringe F001; 38 named for the studies""",
    """THE COUNT: 369 named researchers and six companies — 330
across the 69 papers and Fringe F001; 38 named for the studies"""))
edits.append(("E15a checks count", "76 checks stand run", "77 checks stand run"))
edits.append(("E15b checks list",
    "067 and 068, Studies",
    "067, 068 and 069, Studies"))
a = (body("edit_detection52.txt", T52) + "\n\n"
     + body("edit_detection53.txt", T53) + "\n\n"
     + body("edit_detection54.txt", T54) + "\n\n"
     + body("edit_detection55.txt", T55) + "\n\n"
     + body("edit_detection56.txt", T56) + "\n\n"
     + body("edit_detection57.txt", T57) + "\n\n"
     + body("edit_detection58.txt", T58) + "\n\n"
     + body("edit_detection59.txt", T59) + "\n\n"
     + body("edit_detection60.txt", T60) + "\n\n"
     + body("edit_detection61.txt", T61) + "\n\n"
     + body("edit_detection62.txt", T62) + "\n\n"
     + body("edit_detection63.txt", T63) + "\n\n"
     + body("edit_detection64.txt", T64) + "\n\n"
     + body("edit_detection65.txt", T65) + "\n\n"
     + body("edit_detection66.txt", T66) + "\n\n"
     + body("edit_detection67.txt", T67) + "\n\n"
     + body("edit_detection68.txt", T68))
edits.append(("E16 detection", a, a + "\n\n" + body("edit_detection69.txt")))
a = body("edit_drawing68.txt", T68)
edits.append(("E18 drawing", a, body("edit_drawing69.txt") + "\n\n" + a))
for name, old, new in edits:
    n = src.count(old)
    if n != 1:
        print(f"FAIL {name}: anchor occurs {n} times"); sys.exit(1)
    src = src.replace(old, new, 1); print(f"ok {name}")
# Ruixiang Zhang's novelty score line at 1.5.6, updated in place:
# the entry is located by its header, the line by its own text.
head = "PAPER 038 — Ruixiang Zhang (Chapter 56),"
assert src.count(head) == 1, src.count(head)
i = src.index(head)
j = src.index("(Paper 038.)", i) + len("(Paper 038.)")
block = src[i:j]
old_line = ("NOVELTY SCORE\n(first drawing 2026-11-24; last updated\n"
            "2026-11-24): True 1, False 0, Unknown 18,\nFiction 0.")
assert block.count(old_line) == 1, block.count(old_line)
new_block = block.replace(old_line,
    "NOVELTY SCORE\n(first drawing 2026-11-24; last updated\n"
    "2026-11-25): True 2, False 0, Unknown 27,\nFiction 0.", 1)
new_block += ("\nPaper 069 adds its own increments, carried\n"
              "whole: True +1 — the verified internal\n"
              "arithmetic (87.1.3); Unknown +9 — the five\n"
              "new concepts standing attributed\n"
              "(1.2.849-1.2.853) and the four questions\n"
              "(Q311-Q314). (Paper 069.)")
src = src[:i] + new_block + src[j:]
print("ok E13b Zhang novelty line")
marker = ' ("section", """# Foundations — the level-zero layer (charter rule 9)'
assert src.count(marker) == 1
concepts = "".join(f'    ("scroll", """{body(f"c{n}.txt")}"""),\n' for n in range(849, 854))
src = src.replace(marker, concepts + "   " + marker, 1); print("ok concepts insert")
marker2 = ' ("section", """# The epistemic registry — what this phext holds, and how surely'
assert src.count(marker2) == 1
fnds = f'    ("scroll", """{body("f381.txt")}"""),\n'
src = src.replace(marker2, fnds + "   " + marker2, 1); print("ok foundations insert")
tail_txt = body("ch86_31.txt", T68)
tail = tail_txt + '"""),\n]'
assert src.count(tail) == 1, src.count(tail)
parts = []
for kind, fn in [("chapter", "ch87_11.txt"), ("scroll", "ch87_12.txt"),
                 ("scroll", "ch87_13.txt"), ("scroll", "ch87_14.txt"),
                 ("scroll", "ch87_15.txt"), ("scroll", "ch87_16.txt"),
                 ("section", "ch87_21.txt"), ("scroll", "ch87_22.txt"),
                 ("section", "ch87_31.txt")]:
    parts.append(f'    ("{kind}", """{body(fn)}"""),\n')
src = src.replace(tail, tail_txt + '"""),\n' + "".join(parts) + ']', 1)
print("ok chapter 87 insert")
open(BUILDER, "w", encoding="utf-8").write(src)
print("builder updated")
