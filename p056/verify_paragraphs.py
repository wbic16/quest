#!/usr/bin/env python3
"""Paragraph-rule verification for Paper 056 (the P054 lesson):
every anchored edit's marker sentence must be present in the
BUILT phext — counts closing is not content landed. Prints the
per-edit table; any MISSING stops the pass."""
import re, sys

PHEXT = "/home/hatch/workspace/research-tracker/research.phext"
raw = open(PHEXT, encoding="utf-8").read()
flat = re.sub(r"\s+", " ", raw)

MARKERS = [
    ("E1 narrative title", "v70 (after Paper 056, 2026-11-24)"),
    ("E2 narrative append", "the ancestor arrives third in its own line"),
    ("E3 source index", "Paper 056 — Chuang, Xie, Luo, Kim, Glass & He, 'DoLa: Decoding by"),
    ("E4 ledger", "Paper 056 (Chuang et al., DoLa) entered eleven concepts"),
    ("E5 concept map count", "CLUSTERS (756 canonical concepts after Paper 056)"),
    ("E6 AT extension", "Paper 056 — DoLa (Chuang et al.), Chapter 74: the cluster's thirteenth paper"),
    ("E7 foundations door", "Paper 056 adds no foundation: the Jensen-Shannon divergence its selection rule maximizes"),
    ("E8 machines", "MACHINE — THE BUCKET-VALIDATION MACHINE (Paper 056)"),
    ("E9 tally", "After Paper 056: 231 state machines are held (196 stated, 35 inferred)."),
    ("E10 reference append", "arXiv:2309.03883 — Chapter 74."),
    ("E11 standoff count", "and so on to 74.3.1 — 73 of them"),
    ("E12 path", "Paper 056 — DoLa (Chuang et al.), filed as Chapter 74: cluster AT extended to thirteen papers"),
    ("E13 researchers", "PAPER 056 — Yung-Sung Chuang, Yujia Xie, Hongyin Luo, Yoon Kim, James Glass, Pengcheng He"),
    ("E14 count line", "THE COUNT: 287 named researchers and five companies — 248 across the 56 papers"),
    ("E15a checks count", "64 checks stand run"),
    ("E15b checks list", "054, 055 and 056, Studies"),
    ("E16 detection", "Paper 056 (Chuang et al., DoLa): no evidence found"),
    ("E18 drawing", "Paper 056 — the model's own past, drawn."),
    ("chapter heading", "# Chapter 74 — Paper 056: DoLa: Decoding by Contrasting Layers Improves Factuality in Large Language Models (Chuang, Xie, Luo, Kim, Glass & He)"),
    ("ch74 74.1.2", "# 74.1.2 — State machines"),
    ("ch74 74.1.3", "# 74.1.3 — The house check"),
    ("ch74 74.1.4", "# 74.1.4 — Caveats and the state of the text"),
    ("ch74 74.1.5", "# 74.1.5 — Open questions, and novelty by author"),
    ("ch74 74.1.6", "# 74.1.6 — Author check"),
    ("ch74 74.2.1", "# 74.2.1 — The amateur, found inside"),
    ("ch74 74.2.2", "# 74.2.2 — Cluster placement"),
    ("ch74 74.3.1", "# 74.3.1 — References and imports"),
    ("74.1.1 delta marker", "CLUSTER AT EXTENDED — its thirteenth paper"),
    ("74.1.1 order fact", "the ancestor arrives third in its own line, the mirror of Paper 050"),
    ("74.1.3 fallback marker", "Where the hand replaced the instrument, named as fallback"),
    ("74.1.4 caveat marker", "The exception clause names the wrong model size"),
    ("74.1.5 Q259", "Q259. THE BUCKET QUESTION."),
    ("74.1.5 Q262", "Q262. THE REFUSAL INHERITANCE."),
    ("74.1.6 verdict", "AUTHOR CHECK #64 — NO EVIDENCE FOUND."),
    ("74.2.2 J marker", "1.2.716 remains J's only resident"),
]
for n in range(746, 757):
    MARKERS.append((f"concept 1.2.{n}", f"# 1.2.{n} —"))

missing = 0
for name, marker in MARKERS:
    ok = marker in flat
    if not ok:
        missing += 1
    print(f"{'ok ' if ok else 'MISSING'} {name}: {marker[:70]}")
print(f"\n{len(MARKERS) - missing}/{len(MARKERS)} markers present")
sys.exit(1 if missing else 0)
