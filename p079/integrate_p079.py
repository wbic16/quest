#!/usr/bin/env python3
"""Paper 079 integration: anchored edits + structural inserts.
Mirrors integrate_p078.py line for line. All four authors
are new to the book as authors (Prairie, Novack,
Berg-Kirkpatrick, Fu -- no full name of any of the four
standing anywhere in the built tracker before this filing;
Prairie's surname standing three times, every one a
citation of this very work in Chapter 56's lineage lists);
no vector is drawn or updated, the chapter's researchers
entry taking the capsule form. The work is Hayden Prairie,
Zachary Novack, Taylor Berg-Kirkpatrick & Daniel Y. Fu,
'Parcae: Scaling Laws For Stable Looped Language Models'
(arXiv:2604.12946v1, the only version, submitted
2026-04-14), queue rank 45, leg 41 of the network walk --
a pre-processed pass: cluster AT extended (its
twenty-first paper; the trajectory steadied by
construction and priced by laws), cluster J weighed a
twenty-sixth time and not joined (the inherited halting a
stopping rule read off the judged run's own states; the
spectral condition a property of the model's own
parameters; the laws prices set before any run), no held
concept revised, no foundation laid. The concept count
reaches 920 -- Pass #42's restructuring trigger, met
exactly; Restructuring Pass #43 falls due before Paper
080. The registry-proof leg is the TLUF solver (Lean
exiled 2026-11-24). Single-writer discipline: the
builder's sha256 is asserted at the head, before any
edit."""
import hashlib, sys
BUILDER = "/home/hatch/workspace/research-tracker/build_research_phext.py"
EXPECTED_BUILDER_SHA = "005dcaef7d1839840ed3e29ee6284b24dc9b35ed5ec94d1ca9d7414518558565"
actual = hashlib.sha256(open(BUILDER, "rb").read()).hexdigest()
if actual != EXPECTED_BUILDER_SHA:
    print(f"STOP: builder sha256 {actual} != integrated state {EXPECTED_BUILDER_SHA}")
    sys.exit(1)
print("builder sha256 verified:", actual)
T = "/home/hatch/workspace/thirst-quest/p079/texts/"
T78 = "/home/hatch/workspace/thirst-quest/p078/texts/"
T77 = "/home/hatch/workspace/thirst-quest/p077/texts/"
T76 = "/home/hatch/workspace/thirst-quest/p076/texts/"
T75 = "/home/hatch/workspace/thirst-quest/p075/texts/"
T74 = "/home/hatch/workspace/thirst-quest/p074/texts/"
T73 = "/home/hatch/workspace/thirst-quest/p073/texts/"
T72 = "/home/hatch/workspace/thirst-quest/p072/texts/"
T71 = "/home/hatch/workspace/thirst-quest/p071/texts/"
T70 = "/home/hatch/workspace/thirst-quest/p070/texts/"
T69 = "/home/hatch/workspace/thirst-quest/p069/texts/"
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
    "# World-model narrative — v92 (after Paper 078, 2026-11-25)",
    "# World-model narrative — v93 (after Paper 079, 2026-11-25)"))
a = body("edit_narrative78.txt", T78)
edits.append(("E2 narrative append", a, a + "\n\n" + body("edit_narrative79.txt")))
a = body("edit_srcindex78.txt", T78)
edits.append(("E3 source index", a, a + "\n\n" + body("edit_srcindex79.txt")))
a = body("edit_ledger78.txt", T78)
edits.append(("E4 ledger", a, a + "\n\n" + body("edit_ledger79.txt")))
edits.append(("E5 concept map count",
    "CLUSTERS (913 canonical concepts after Paper 078)",
    "CLUSTERS (920 canonical concepts after Paper 079)"))
a76 = body("edit_at76.txt", T76)
tail_at = a76[a76.index("Standoff\nmap for the extension\n(1.2.896-1.2.901)"):]
assert tail_at.startswith("Standoff\nmap for the extension"), repr(tail_at[:60])
assert src.count(tail_at) == 1, src.count(tail_at)
edits.append(("E6 concept map AT extension", tail_at, tail_at + "\n\n" + body("edit_at79.txt")))
a = body("edit_machines78.txt", T78)
assert a.startswith("Paper 078's machines (Chapter 96):"), repr(a[:60])
edits.append(("E8 machines", a, a + "\n\n" + body("edit_machines79.txt")))
a = body("edit_tally78.txt", T78)
edits.append(("E9 tally", a, body("edit_tally79.txt")))
a = body("edit_ref78.txt", T78)
edits.append(("E10 reference append", a, a + " " + body("edit_ref79.txt")))
edits.append(("E11 standoff count",
    "and so on to 96.3.1 — 95 of them",
    "and so on to 97.3.1 — 96 of them"))
a78p = body("edit_path78.txt", T78)
a = a78p[a78p.index("NEXT:"):]
assert src.count(a) == 1, src.count(a)
edits.append(("E12 path", a, "\n\n" + body("edit_path79.txt")))
a78r = body("edit_researchers78.txt", T78)
a = a78r[a78r.index("The author check (#86,\n96.1.6)"):]
assert src.count(a) == 1, src.count(a)
edits.append(("E13 researchers", a, a + "\n\n" + body("edit_researchers79.txt")))
edits.append(("E14 count line",
    """THE COUNT: 467 named researchers and six companies — 437
across the 78 papers and Fringe F001; 38 named for the studies""",
    """THE COUNT: 471 named researchers and six companies — 441
across the 79 papers and Fringe F001; 38 named for the studies"""))
edits.append(("E15a checks count", "86 checks stand run", "87 checks stand run"))
edits.append(("E15b checks list",
    "073, 074, 075, 076, 077 and 078, Studies",
    "073, 074, 075, 076, 077, 078 and 079, Studies"))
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
     + body("edit_detection68.txt", T68) + "\n\n"
     + body("edit_detection69.txt", T69) + "\n\n"
     + body("edit_detection70.txt", T70) + "\n\n"
     + body("edit_detection71.txt", T71) + "\n\n"
     + body("edit_detection72.txt", T72) + "\n\n"
     + body("edit_detection73.txt", T73) + "\n\n"
     + body("edit_detection74.txt", T74) + "\n\n"
     + body("edit_detection75.txt", T75) + "\n\n"
     + body("edit_detection76.txt", T76) + "\n\n"
     + body("edit_detection77.txt", T77) + "\n\n"
     + body("edit_detection78.txt", T78))
edits.append(("E16 detection", a, a + "\n\n" + body("edit_detection79.txt")))
a = body("edit_drawing78.txt", T78)
edits.append(("E18 drawing", a, body("edit_drawing79.txt") + "\n\n" + a))
for name, old, new in edits:
    n = src.count(old)
    if n != 1:
        print(f"FAIL {name}: anchor occurs {n} times"); sys.exit(1)
    src = src.replace(old, new, 1); print(f"ok {name}")
marker = ' ("section", """# Foundations — the level-zero layer (charter rule 9)'
assert src.count(marker) == 1
concepts = "".join(f'    ("scroll", """{body(f"c{n}.txt")}"""),\n' for n in range(914, 921))
src = src.replace(marker, concepts + "   " + marker, 1); print("ok concepts insert")
tail_txt = body("ch96_31.txt", T78)
tail = tail_txt + '"""),\n]'
assert src.count(tail) == 1, src.count(tail)
parts = []
for kind, fn in [("chapter", "ch97_11.txt"), ("scroll", "ch97_12.txt"),
                 ("scroll", "ch97_13.txt"), ("scroll", "ch97_14.txt"),
                 ("scroll", "ch97_15.txt"), ("scroll", "ch97_16.txt"),
                 ("section", "ch97_21.txt"), ("scroll", "ch97_22.txt"),
                 ("section", "ch97_31.txt")]:
    parts.append(f'    ("{kind}", """{body(fn)}"""),\n')
src = src.replace(tail, tail_txt + '"""),\n' + "".join(parts) + ']', 1)
print("ok chapter 97 insert")
open(BUILDER, "w", encoding="utf-8").write(src)
print("builder updated")
