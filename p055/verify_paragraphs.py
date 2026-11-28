#!/usr/bin/env python3
"""Paragraph-rule verification for Paper 055 (the P054 lesson):
every anchored edit's marker sentence must be present in the
BUILT phext — counts closing is not content landed. Prints the
per-edit table; any MISSING stops the pass."""
import re, sys

PHEXT = "/home/hatch/workspace/research-tracker/research.phext"
raw = open(PHEXT, encoding="utf-8").read()
flat = re.sub(r"\s+", " ", raw)

MARKERS = [
    ("E1 narrative title", "v69 (after Paper 055, 2026-11-24)"),
    ("E2 narrative append", "Leg sixteen of the network walk"),
    ("E3 source index", "Paper 055 — Zhu, Wang, Hua, Zhang,"),
    ("E4 ledger", "Paper 055 (Chapter 73; Zhu et al.,"),
    ("E5 concept map count", "CLUSTERS (745 canonical concepts after Paper 055)"),
    ("E6 AT extension", "Paper 055 extends the cluster (Chapter 73)"),
    ("E7 foundations door", "Paper 055 lays no foundation and coins no word"),
    ("E8 machines index", "Paper 055's machines (Chapter 73)"),
    ("E9 tally", "After Paper 055: 229 state machines are held (194 stated, 35 inferred)."),
    ("E10 reference append", "arXiv:2510.25741 — Chapter 73."),
    ("E11 standoff count", "and so on to 73.3.1 — 72 of them"),
    ("E12 path", "Paper 055 — Scaling Latent Reasoning via Looped Language Models (Zhu and thirty-two colleagues)"),
    ("E13 researchers", "PAPER 055 — Rui-Jie Zhu, Zixuan Wang,"),
    ("E14 count line", "THE COUNT: 281 named researchers and five companies — 242 across the 55 papers"),
    ("E15a checks count", "63 checks stand run"),
    ("E15b checks list", "053, 054 and 055, Studies"),
    ("E16 detection", "Paper 055 — Rui-Jie Zhu, Zixuan Wang, Kai Hua, Tianyu Zhang, Ziniu Li, Haoran Que, Boyi Wei"),
    ("E17 pass 34 log", "- Pass #34 (2026-11-24; Paper 055 filing; concept-count trigger"),
    ("E18 drawing", "Paper 055 — the administered loop, drawn."),
    ("chapter heading", "# Chapter 73 — Paper 055: Scaling Latent Reasoning via Looped Language Models"),
    ("ch73 73.1.2", "# 73.1.2 — State machines"),
    ("ch73 73.1.3", "# 73.1.3 — The house check"),
    ("ch73 73.1.4", "# 73.1.4 — Caveats and the state of the text"),
    ("ch73 73.1.5", "# 73.1.5 — Open questions, and novelty by author"),
    ("ch73 73.1.6", "# 73.1.6 — Author check"),
    ("ch73 73.2.1", "# 73.2.1 — The axis gets its instruments"),
    ("ch73 73.2.2", "# 73.2.2 — Cluster placement"),
    ("ch73 73.3.1", "# 73.3.1 — References and imports"),
]
for n in range(733, 746):
    MARKERS.append((f"concept 1.2.{n}", f"# 1.2.{n} —"))

missing = 0
for name, marker in MARKERS:
    m = re.sub(r"\s+", " ", marker)
    c = flat.count(m)
    status = "LANDED" if c >= 1 else "MISSING"
    if c == 0:
        missing += 1
    print(f"{name:24s} count={c}  {status}")
print(f"\n{len(MARKERS)} markers, {missing} missing")
sys.exit(1 if missing else 0)
