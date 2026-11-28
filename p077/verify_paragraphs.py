#!/usr/bin/env python3
"""Paragraph rule: every anchored edit's marker sentence must be
present in the built phext (Phase A or final build, given as argv).
A missing marker stops the pass before the solver leg."""
import sys
path = sys.argv[1] if len(sys.argv) > 1 else "/home/hatch/workspace/research-tracker/research.phext"
trk = open(path, encoding="utf-8").read()
MARKERS = [
 ("E1", "World-model narrative — v91 (after Paper 077, 2026-11-25)"),
 ("E2", "Ninety-fifth walk: the examination is\nrebuilt against its solver (Paper 077,"),
 ("E3", "Paper 077 — Zellers et al., 'HellaSwag:\nCan a Machine Really Finish Your Sentence?',\narXiv:1905.07830v1 — Chapter 95."),
 ("E4", "Paper 077 (Zellers et al.,\nHellaSwag: Can a Machine Really\nFinish Your Sentence?) entered\nsix concepts (1.2.902-1.2.907)"),
 ("E5", "CLUSTERS (907 canonical concepts after Paper 077)"),
 ("E6a", "EXTENSION at Chapter 95 (Paper 077):"),
 ("E6b", "Standoff map for the extension of\ncluster AY (1.2.902-1.2.907)"),
 ("E8", "Paper 077's machines (Chapter 95):"),
 ("E9", "THE LEDGER (at Paper 077, 2026-11-25): 2,089 entries."),
 ("E10", "Paper 077's frontier (95.3.1) adds nineteen more"),
 ("E11", "and so on to 95.3.1 — 94 of them"),
 ("E12a", "7. Paper 077 (Chapter 95) — the\nexamination rebuilt against its"),
 ("E12b", "canonical concepts; questions stand\nopen at Q347."),
 ("E13", "PAPER 077 — Rowan Zellers, Ari\nHoltzman, Yonatan Bisk, Ali"),
 ("E14", "THE COUNT: 460 named researchers and six companies — 430\nacross the 77 papers and Fringe F001; 38 named for the studies"),
 ("E15a", "85 checks stand run"),
 ("E15b", "073, 074, 075, 076 and 077, Studies"),
 ("E16", "and Paper 077's five (Zellers,"),
 ("E18", "Paper 077 draws four vectors and\nupdates a fifth."),
 ("E19", "REVISED at Paper 077 (Chapter 95),"),
 ("C902", "# 1.2.902 — the Goldilocks zone"),
 ("C903", "# 1.2.903 — the co-evolving benchmark"),
 ("C904", "# 1.2.904 — the zero-shot category split"),
 ("C905", "# 1.2.905 — the context-free control"),
 ("C906", "# 1.2.906 — adversarial transfer"),
 ("C907", "# 1.2.907 — the generated negative"),
 ("CH95", "# Chapter 95 — Paper 077: HellaSwag: Can a Machine Really Finish Your Sentence? (Zellers et al.)"),
 ("CH9512", "# 95.1.2 — State machines"),
 ("CH9513", "# 95.1.3 — The house check"),
 ("CH9516", "# 95.1.6 — Author check #85"),
 ("CH9522", "# 95.2.2 — Cluster placement"),
 ("Q344", "Q344, THE FIVE ENDINGS."),
 ("Q347", "Q347, THE TRANSFER OF HARDNESS."),
]
bad = 0
for name, m in MARKERS:
    n = trk.count(m)
    print(f"{name:8s} {'PRESENT' if n == 1 else ('MISSING' if n == 0 else 'DUP x' + str(n))}  {m[:64]!r}")
    if n != 1:
        bad += 1
print("PARAGRAPH RULE:", "ALL PRESENT" if bad == 0 else f"{bad} MARKERS BAD — STOP")
sys.exit(1 if bad else 0)
