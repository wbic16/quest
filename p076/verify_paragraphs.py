#!/usr/bin/env python3
"""Paragraph rule: every anchored edit's marker sentence must be
present in the built phext (Phase A or final build, given as argv).
A missing marker stops the pass before the solver leg."""
import sys
path = sys.argv[1] if len(sys.argv) > 1 else "/home/hatch/workspace/research-tracker/research.phext"
trk = open(path, encoding="utf-8").read()
MARKERS = [
 ("E1", "World-model narrative — v90 (after Paper 076, 2026-11-25)"),
 ("E2", "Paper 076 — Dehghani et al.,\n'Universal Transformers'"),
 ("E3", "Paper 076 — Dehghani et al., 'Universal\nTransformers', arXiv:1807.03819v3 — Chapter 94."),
 ("E4", "Paper 076 (Dehghani et al.,\nUniversal Transformers) entered\nsix concepts (1.2.896-1.2.901)"),
 ("E5", "CLUSTERS (901 canonical concepts after Paper 076)"),
 ("E6", "Paper 076 extends the cluster\n(Chapter 94): 1.2.896"),
 ("E8", "Paper 076's machines (Chapter 94):\nthe universal recurrence machine"),
 ("E9", "After Paper 076: 285 state machines\nare held (248 stated, 37 inferred)."),
 ("E10", "Kaiser, 'Universal Transformers',\narXiv:1807.03819v3 — Chapter 94."),
 ("E11", "and so on to 94.3.1 — 93 of them"),
 ("E12a", "Paper 076 — Universal\nTransformers (Dehghani et al.),"),
 ("E12b", "restructuring pass falls due —\n901 canonical concepts cross the\n900 line set by Pass #41"),
 ("E13", "PAPER 076 — Mostafa Dehghani,\nStephan Gouws, Oriol Vinyals,"),
 ("E14", "THE COUNT: 459 named researchers and six companies — 429\nacross the 76 papers and Fringe F001; 38 named for the studies"),
 ("E15a", "84 checks stand run"),
 ("E15b", "074, 075 and 076, Studies"),
 ("E16", "Paper 076 (Dehghani et al.,\nUniversal Transformers): no\nevidence found of use without"),
 ("E18", "Paper 076 — the ancestor at the\nhead of the line."),
 ("E19", "REVISED IN PLACE at Paper 076 (Chapter 94):"),
 ("C896", "Concept: per-position halting"),
 ("C897", "Concept: the ponder time"),
 ("C898", "Concept: the two-dimensional coordinate embedding"),
 ("C899", "Concept: the remainder-weighted state"),
 ("C900", "Concept: universality by scalable depth"),
 ("C901", "Concept: the sharpening trajectory"),
 ("CH94", "# Chapter 94 — Paper 076: Universal Transformers (Dehghani et al.)"),
 ("CH9413", "# 94.1.3 — The house check"),
 ("CH9416", "# 94.1.6 — Author check #84"),
 ("CH9422", "# 94.2.2 — Cluster placement"),
 ("Q340", "Q340"),
 ("Q343", "Q343"),
]
bad = 0
for name, m in MARKERS:
    n = trk.count(m)
    print(f"{name:8s} {'PRESENT' if n == 1 else ('MISSING' if n == 0 else 'DUP x' + str(n))}  {m[:64]!r}")
    if n != 1:
        bad += 1
print("PARAGRAPH RULE:", "ALL PRESENT" if bad == 0 else f"{bad} MARKERS BAD — STOP")
sys.exit(1 if bad else 0)
