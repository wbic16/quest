#!/usr/bin/env python3
"""Paragraph-rule verification for Paper 057 (the P054 lesson):
every anchored edit's marker sentence must be present in the
BUILT phext — counts closing is not content landed. Prints the
per-edit table; any MISSING stops the pass."""
import re, sys

PHEXT = "/home/hatch/workspace/research-tracker/research.phext"
raw = open(PHEXT, encoding="utf-8").read()
flat = re.sub(r"\s+", " ", raw)

MARKERS = [
    ("E1 narrative title", "v71 (after Paper 057, 2026-11-25)"),
    ("E2 narrative append", "its counts and headline averages recompute exactly from the artifact"),
    ("E3 source index", "Paper 057 — He, Luo, Bai, Hu, Thai, Shen, Hu, Han, Huang, Zhang, Liu, Qi, Liu & Sun, 'OlympiadBench: A"),
    ("E4 ledger", "Paper 057 (He et al., OlympiadBench) entered twelve concepts"),
    ("E5 concept map count", "CLUSTERS (768 canonical concepts after Paper 057)"),
    ("E6 AY extension", "Standoff map for the extension of cluster AY — THE ANSWER KEY: THE MEASURE AS A FIXED TABLE (Paper 057, Chapter 75; its second paper)"),
    ("E7 foundations door", "Paper 057 adds no foundation: the exact-match verdict its scoring pipeline opens with"),
    ("E8 machines", "MACHINE — THE AUTOMATIC SCORING MACHINE (Paper 057)"),
    ("E9 tally", "After Paper 057: 234 state machines are held (199 stated, 35 inferred)."),
    ("E10 reference append", "arXiv:2402.14008 — Chapter 75."),
    ("E11 standoff count", "and so on to 75.3.1 — 74 of them"),
    ("E12 path", "Paper 057 — OlympiadBench (He et al.), filed as Chapter 75: cluster AY extended to two papers"),
    ("E13 researchers", "PAPER 057 — Chaoqun He, Renjie Luo, Yuzhuo Bai, Shengding Hu, Zhen Leng Thai, Junhao Shen, Jinyi Hu, Xu Han,"),
    ("E14 count line", "THE COUNT: 301 named researchers and five companies — 262 across the 57 papers"),
    ("E15a checks count", "65 checks stand run"),
    ("E15b checks list", "055, 056 and 057, Studies"),
    ("E16 detection", "Paper 057 (He et al., OlympiadBench): no evidence found"),
    ("E17 pass 35 log", "- Pass #35 (2026-11-25; Paper 057 filing; concept-count trigger — 768 canonical concepts crosses the 760 line set at Pass #34)"),
    ("E18 drawing", "Paper 057 — the examination hall, drawn."),
    ("chapter heading", "# Chapter 75 — Paper 057: OlympiadBench: A Challenging Benchmark for Promoting AGI with Olympiad-Level Bilingual Multimodal Scientific Problems (He, Luo, Bai, Hu, Thai, Shen, Hu, Han, Huang, Zhang, Liu, Qi, Liu & Sun)"),
    ("ch75 75.1.2", "# 75.1.2 — State machines"),
    ("ch75 75.1.3", "# 75.1.3 — The house check"),
    ("ch75 75.1.4", "# 75.1.4 — Caveats and the state of the text"),
    ("ch75 75.1.5", "# 75.1.5 — Open questions, and novelty by author"),
    ("ch75 75.1.6", "# 75.1.6 — Author check"),
    ("ch75 75.2.1", "# 75.2.1 — The table that shows its work"),
    ("ch75 75.2.2", "# 75.2.2 — Cluster placement"),
    ("ch75 75.3.1", "# 75.3.1 — References and imports"),
    ("75.1.1 delta marker", "CLUSTER AY EXTENDED — its second paper"),
    ("75.1.1 pass marker", "Restructuring Pass #35 falls in this taking-in"),
    ("75.1.3 fallback marker", "Where the hand replaced the instrument, named as fallback"),
    ("75.1.4 caveat marker", "the sentence survives only by naming the second-best as best"),
    ("75.1.5 Q263", "Q263. THE COLLECTED-POOL QUESTION."),
    ("75.1.5 Q266", "Q266. THE UNSIZED ERROR."),
    ("75.1.6 verdict", "AUTHOR CHECK #65 — NO EVIDENCE FOUND."),
    ("75.2.2 J marker", "1.2.716 remains J's only resident mechanism"),
]
for n in range(757, 769):
    MARKERS.append((f"concept 1.2.{n}", f"# 1.2.{n} —"))

missing = 0
for name, marker in MARKERS:
    ok = marker in flat
    if not ok:
        missing += 1
    print(f"{'ok ' if ok else 'MISSING'} {name}: {marker[:70]}")
print(f"\n{len(MARKERS) - missing}/{len(MARKERS)} markers present")
sys.exit(1 if missing else 0)
