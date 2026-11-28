#!/usr/bin/env python3
"""Paragraph-rule verification for Paper 067 (the P054 lesson):
every anchored edit's marker sentence must be present in the
BUILT phext -- counts closing is not content landed. Prints the
per-edit table; any MISSING stops the pass."""
import re, sys

PHEXT = "/home/hatch/workspace/research-tracker/research.phext"
raw = open(PHEXT, encoding="utf-8").read()
flat = re.sub(r"\s+", " ", raw)

MARKERS = [
    ("E1 narrative title", "v81 (after Paper 067, 2026-11-25)"),
    ("E2 narrative append", "The contrast line's founding ancestor, filed after its descendants"),
    ("E3 source index", "Paper 067 — Xiang Lisa Li, Ari Holtzman, Daniel Fried, Percy Liang, Jason Eisner, Tatsunori Hashimoto, Luke Zettlemoyer & Mike Lewis, 'Contrastive Decoding: Open-ended Text Generation as Optimization', arXiv:2210.15097v2 — Chapter 85."),
    ("E4 ledger", "Paper 067 (Li, Holtzman, Fried, Liang, Eisner, Hashimoto, Zettlemoyer & Lewis, Contrastive Decoding) entered eight concepts"),
    ("E4b ledger trigger", "THE RESTRUCTURING TRIGGER IS REACHED with this filing"),
    ("E5 concept map count", "CLUSTERS (843 canonical concepts after Paper 067)"),
    ("E6 AT extension", "Paper 067 extends the cluster (Chapter 85): 1.2.836 the plausibility constraint"),
    ("E6b AT standoff J", "weighs cluster J at 85.2.2 — not joined, the score a preference among the judged object's own candidates rather than a verdict of it"),
    ("E8 machines", "Paper 067's machines (Chapter 85): the contrastive decoding machine"),
    ("E9 tally", "After Paper 067: 259 state machines are held (222 stated, 37 inferred)."),
    ("E10 reference append", "Li, Holtzman, Fried, Liang, Eisner, Hashimoto, Zettlemoyer & Lewis, 'Contrastive Decoding: Open-ended Text Generation as Optimization', arXiv:2210.15097v2 — Chapter 85."),
    ("E11 standoff count", "and so on to 85.3.1 — 84 of them"),
    ("E12 path", "Paper 067 — Contrastive Decoding: Open-ended Text Generation as Optimization (Li, Holtzman, Fried, Liang, Eisner, Hashimoto, Zettlemoyer & Lewis), filed as Chapter 85: cluster AT extended through the contrast line to nineteen papers"),
    ("E12b path NEXT", "843 canonical concepts cross the 840 line set by Pass #38, and the restructure runs as its own pass; the next paper trigger stands at Paper 070; questions stand open at Q306."),
    ("E13 researchers", "PAPER 067 — Xiang Lisa Li, Ari Holtzman, Daniel Fried, Percy Liang, Jason Eisner, Tatsunori Hashimoto, Luke Zettlemoyer, Mike Lewis (eight authors; six new to the book, Zettlemoyer and Lewis returning)"),
    ("E14 count line", "THE COUNT: 365 named researchers and six companies — 326 across the 67 papers"),
    ("E15a checks count", "75 checks stand run"),
    ("E15b checks list", "056, 057, 058, 059, 060, 061, 062, 063, 064, 065, 066 and 067, Studies"),
    ("E16 detection", "Paper 067 (Li, Holtzman, Fried, Liang, Eisner, Hashimoto, Zettlemoyer & Lewis, Contrastive Decoding): no evidence found of use without naming"),
    ("E18 drawing", "Paper 067 — the elder and the child."),
    ("E19 revision 525", "The founding form carries no strength coefficient — the difference's weight is one."),
    ("E19b revision source", "Source: Paper 067 (the founding text); the lineage as Paper 038 states it."),
    ("chapter heading", "# Chapter 85 — Paper 067: Contrastive Decoding: Open-ended Text Generation as Optimization (Li, Holtzman, Fried, Liang, Eisner, Hashimoto, Zettlemoyer & Lewis)"),
    ("ch85 85.1.2", "# 85.1.2 — State machines"),
    ("ch85 85.1.3", "# 85.1.3 — The house check"),
    ("ch85 85.1.4", "# 85.1.4 — Caveats"),
    ("ch85 85.1.5", "# 85.1.5 — Open questions, novelty"),
    ("ch85 85.1.6", "# 85.1.6 — Author check #75"),
    ("ch85 85.2.1", "# 85.2.1 — Synthesis: the ancestor corrects its descendants"),
    ("ch85 85.2.2", "# 85.2.2 — Cluster placement"),
    ("ch85 85.3.1", "# 85.3.1 — References"),
    ("c836", "# 1.2.836 — the plausibility constraint"),
    ("c837", "# 1.2.837 — the amateur"),
    ("c838", "# 1.2.838 — the failure-mode mirror"),
    ("c839", "# 1.2.839 — distinguishability"),
    ("c840", "# 1.2.840 — the trained amateur"),
    ("c841", "# 1.2.841 — the scale-gap law"),
    ("c842", "# 1.2.842 — the less-informed listener"),
    ("c843", "# 1.2.843 — the likelihood trap"),
    ("house check count", "seventeen pass; ten further checks were worked by hand"),
    ("Q303", "Q303, THE CONSTRAINT QUESTION"),
    ("Q304", "Q304, THE TRAINED-AMATEUR QUESTION"),
    ("Q305", "Q305, THE DISTINGUISHABILITY QUESTION"),
    ("Q306", "Q306, THE RHYME QUESTION"),
    ("J holding line", "1.2.716 remains J's only resident"),
    ("novelty index", "NOVELTY INDEX. (8 + 0.5)/843 = 0.0101"),
    ("delta line", "THE DELTA. Eight concepts (1.2.836-1.2.843), no foundation laid, one held concept revised"),
    ("trigger note", "THE RESTRUCTURING TRIGGER IS REACHED"),
]

bad = 0
for name, marker in MARKERS:
    ok = marker in flat
    print(("ok      " if ok else "MISSING ") + name)
    if not ok:
        bad += 1
print(f"{len(MARKERS) - bad}/{len(MARKERS)} markers present")
sys.exit(1 if bad else 0)
