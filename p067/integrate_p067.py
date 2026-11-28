#!/usr/bin/env python3
"""Paper 067 integration: anchored edits + structural inserts.
Mirrors integrate_p066.py line for line, minus the foundation
machinery (Paper 067 lays no foundation), plus one anchored
in-place revision integrate_p066 did not need: the held
concept 1.2.525. The work is Li, Holtzman, Fried, Liang,
Eisner, Hashimoto, Zettlemoyer & Lewis, 'Contrastive
Decoding: Open-ended Text Generation as Optimization'
(arXiv:2210.15097v2, submitted 2022-10-27, last revised
2023-07-10), queue rank 31, leg 28 of the network walk -- a
pre-processed pass: cluster AT extended through the contrast
line (its nineteenth paper; the founding shape's first
filing; the line's eighth chapter filing), cluster J weighed
and not joined (the reference distinct and the spending
inside the judged computation, but the score a preference
among the judged object's own candidates, not a verdict of
it; the weighing testifies on Q288 as narrowed at Chapter
84), one held concept revised in place (1.2.525). THE
RESTRUCTURING TRIGGER IS REACHED: 843 canonical concepts
cross the 840 line set by Pass #38; the paper is filed and
the restructure stands for its own briefed pass. The
registry-proof leg is the TLUF solver (Lean exiled
2026-11-24)."""
import sys
BUILDER = "/home/hatch/workspace/research-tracker/build_research_phext.py"
T = "/home/hatch/workspace/thirst-quest/p067/texts/"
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
    "# World-model narrative — v80 (after Paper 066, 2026-11-25)",
    "# World-model narrative — v81 (after Paper 067, 2026-11-25)"))
a = body("edit_narrative66.txt", T66)
edits.append(("E2 narrative append", a, a + "\n\n" + body("edit_narrative67.txt")))
a = body("edit_srcindex66.txt", T66)
edits.append(("E3 source index", a, a + "\n\n" + body("edit_srcindex67.txt")))
a = body("edit_ledger66.txt", T66)
edits.append(("E4 ledger", a, a + "\n\n" + body("edit_ledger67.txt")))
edits.append(("E5 concept map count",
    "CLUSTERS (835 canonical concepts after Paper 066)",
    "CLUSTERS (843 canonical concepts after Paper 067)"))
a = ("weighs cluster J at 82.2.2 — not\n"
     "joined, the work's verdicts spent\n"
     "at grading — and states the split\n"
     "at 1.2.819.")
assert src.count(a) == 1, src.count(a)
edits.append(("E6 concept map AT extension", a, a + "\n\n" + body("edit_at67.txt")))
a66m = body("edit_machines66.txt", T66)
a = a66m[a66m.rfind("Home:"):]
assert a.startswith("Home: 84.1.2; concepts 1.2.828,"), repr(a[:60])
edits.append(("E8 machines", a, a + "\n\n" + body("edit_machines67.txt")))
a = body("edit_tally66.txt", T66)
edits.append(("E9 tally", a, body("edit_tally67.txt")))
a = body("edit_ref66.txt", T66)
edits.append(("E10 reference append", a, a + " " + body("edit_ref67.txt")))
edits.append(("E11 standoff count",
    "and so on to 84.3.1 — 83 of them",
    "and so on to 85.3.1 — 84 of them"))
a66p = body("edit_path66.txt", T66)
a = a66p[a66p.find("NEXT:"):]
assert a.startswith("NEXT: the\nnext restructuring pass falls due") and a.endswith("Q302."), a[:70]
edits.append(("E12 path", a, "\n\n" + body("edit_path67.txt")))
a = ("The author check (#74,\n"
     "84.1.6) finds no evidence of use\n"
     "without naming for any of the\n"
     "four.")
assert src.count(a) == 1, src.count(a)
edits.append(("E13 researchers", a, a + "\n\n" + body("edit_researchers67.txt")))
edits.append(("E14 count line",
    """THE COUNT: 359 named researchers and six companies — 320
across the 66 papers and Fringe F001; 38 named for the studies""",
    """THE COUNT: 365 named researchers and six companies — 326
across the 67 papers and Fringe F001; 38 named for the studies"""))
edits.append(("E15a checks count", "74 checks stand run", "75 checks stand run"))
edits.append(("E15b checks list",
    "056, 057, 058, 059, 060, 061, 062, 063, 064, 065 and 066, Studies",
    "056, 057, 058, 059, 060, 061, 062, 063, 064, 065, 066 and 067, Studies"))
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
     + body("edit_detection66.txt", T66))
edits.append(("E16 detection", a, a + "\n\n" + body("edit_detection67.txt")))
a = body("edit_drawing66.txt", T66)
edits.append(("E18 drawing", a, body("edit_drawing67.txt") + "\n\n" + a))
old525 = """Concept: contrastive decoding. A decoding
rule (Li et al. 2023): take a strong
predictor's distribution and a weaker,
aligned reference's, and move the choice
away from the reference — in logit form,
z' = z_s + w(z_s - z_w) — so what the
strong predictor knows that the weak one
does not is amplified. The reference must
be aligned: the same vocabulary, the same
task, the same kinds of errors made more
strongly. The known ways of getting one
all cost something: a second, smaller
model; a perturbed prompt (context-aware
decoding); an intermediate layer of the
same dense model (DoLa). Kin in diffusion
models: classifier-free guidance and
autoguidance, which contrast a model
against a degraded version of itself.
Paper 038's move is to find the pair
inside one recurrent trajectory (1.2.526).
Source: Paper 038 (the lineage as the
paper states it)."""
assert src.count(old525) == 1, src.count(old525)
edits.append(("E19 concept 1.2.525 revision", old525, body("edit_525.txt")))
for name, old, new in edits:
    n = src.count(old)
    if n != 1:
        print(f"FAIL {name}: anchor occurs {n} times"); sys.exit(1)
    src = src.replace(old, new, 1); print(f"ok {name}")
marker = ' ("section", """# Foundations — the level-zero layer (charter rule 9)'
assert src.count(marker) == 1
concepts = "".join(f'    ("scroll", """{body(f"c{n}.txt")}"""),\n' for n in range(836, 844))
src = src.replace(marker, concepts + "   " + marker, 1); print("ok concepts insert")
tail_txt = body("ch84_31.txt", T66)
tail = tail_txt + '"""),\n]'
assert src.count(tail) == 1, src.count(tail)
parts = []
for kind, fn in [("chapter", "ch85_11.txt"), ("scroll", "ch85_12.txt"),
                 ("scroll", "ch85_13.txt"), ("scroll", "ch85_14.txt"),
                 ("scroll", "ch85_15.txt"), ("scroll", "ch85_16.txt"),
                 ("section", "ch85_21.txt"), ("scroll", "ch85_22.txt"),
                 ("section", "ch85_31.txt")]:
    parts.append(f'    ("{kind}", """{body(fn)}"""),\n')
src = src.replace(tail, tail_txt + '"""),\n' + "".join(parts) + ']', 1)
print("ok chapter 85 insert")
open(BUILDER, "w", encoding="utf-8").write(src)
print("builder updated")
