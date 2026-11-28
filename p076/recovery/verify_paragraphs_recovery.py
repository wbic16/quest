import sys
sys.path.insert(0, "/home/hatch/workspace/phext")
from parse_phext import parse
live = dict(parse("/home/hatch/workspace/research-tracker/research.phext"))
def flat(t): return " ".join(t.split())
MARKERS = [
 ("1.1.1/1.1.1/1.1.2", "# World-model narrative — v90 (after Paper 076, 2026-11-25)"),
 ("1.1.1/1.1.1/1.1.2", "Paper 076 — Dehghani et al., 'Universal Transformers'"),
 ("1.1.1/1.1.1/1.1.3", "Paper 076 — Dehghani et al., 'Universal Transformers', arXiv:1807.03819v3 — Chapter 94."),
 ("1.1.1/1.1.1/1.1.4", "Paper 076 (Dehghani et al., Universal Transformers) entered six concepts"),
 ("1.1.1/1.1.1/1.1.4", "A restructuring falls due: the count stands at 901 canonical concepts"),
 ("1.1.1/1.1.1/1.1.5", "CLUSTERS (901 canonical concepts after Paper 076)"),
 ("1.1.1/1.1.1/1.1.5", "Paper 076 extends the cluster (Chapter 94): 1.2.896 per-position halting"),
 ("1.1.1/1.1.1/1.1.6", "Paper 076 (Dehghani et al., Universal Transformers): no evidence found of use without naming"),
 ("1.1.1/1.1.1/1.2.523", "REVISED at Paper 076 (Chapter 94), 2026-11-25"),
 ("1.1.1/1.1.1/1.2.523", "both the attention weights and the transition weights are tied across steps"),
 ("1.1.1/1.1.1/1.2.896", "# 1.2.896 — per-position halting"),
 ("1.1.1/1.1.1/1.2.897", "# 1.2.897 — the ponder time"),
 ("1.1.1/1.1.1/1.2.898", "# 1.2.898 — the two-dimensional coordinate embedding"),
 ("1.1.1/1.1.1/1.2.899", "# 1.2.899 — the remainder-weighted state"),
 ("1.1.1/1.1.1/1.2.900", "# 1.2.900 — universality by scalable depth"),
 ("1.1.1/1.1.1/1.2.901", "# 1.2.901 — the sharpening trajectory"),
 ("1.1.1/1.1.1/1.4.1", "Paper 076 — the ancestor at the head of the line."),
 ("1.1.1/1.1.1/1.4.2", "- 1.1.1/1.1.1/94.1.3 —"),
 ("1.1.1/1.1.1/1.4.2", "- 1.1.1/1.1.1/94.1.6 —"),
 ("1.1.1/1.1.1/1.4.4", "- 1.1.1/1.1.1/1.2.896 —"),
 ("1.1.1/1.1.1/1.4.4", "- 1.1.1/1.1.1/1.2.901 —"),
 ("1.1.1/1.1.1/1.4.4", "- 1.1.1/1.1.1/94.1.5 —"),
 ("1.1.1/1.1.1/1.5.2", "Paper 076's machines (Chapter 94): the universal recurrence machine"),
 ("1.1.1/1.1.1/1.5.3", "After Paper 076: 285 state machines are held (248 stated, 37 inferred)."),
 ("1.1.1/1.1.1/1.5.4", "Dehghani, Gouws, Vinyals, Uszkoreit & Kaiser, 'Universal Transformers', arXiv:1807.03819v3 — Chapter 94."),
 ("1.1.1/1.1.1/1.5.4", "and so on to 94.3.1 — 93 of them)"),
 ("1.1.1/1.1.1/1.5.5", "Paper 076 — Universal Transformers (Dehghani et al.), filed as Chapter 94"),
 ("1.1.1/1.1.1/1.5.5", "questions stand open at Q343."),
 ("1.1.1/1.1.1/1.5.6", "PAPER 076 — Mostafa Dehghani, Stephan Gouws, Oriol Vinyals, Jakob Uszkoreit, Łukasz Kaiser"),
 ("1.1.1/1.1.1/1.5.6", "NOVELTY SCORE (first drawing 2026-11-14; last updated 2026-11-25): True 2, False 0, Unknown 32, Fiction 0"),
 ("1.1.1/1.1.1/1.5.6", "THE COUNT: 459 named researchers and six companies — 429 across the 76 papers"),
 ("1.1.1/1.1.1/1.5.6", "84 checks stand run"),
 ("1.1.1/1.1.1/94.1.1", "# Chapter 94 — Paper 076: Universal Transformers (Dehghani et al.)"),
 ("1.1.1/1.1.1/94.1.1", "CLUSTER AT EXTENDED — its twentieth paper"),
 ("1.1.1/1.1.1/94.1.2", "M2, the dynamic halting machine:"),
 ("1.1.1/1.1.1/94.1.2", "M3, the universality reduction:"),
 ("1.1.1/1.1.1/94.1.3", "Forty-four declarations ran under the harness and all forty-four pass"),
 ("1.1.1/1.1.1/94.1.3", "prints the one-attractor gap as -0.008; its own cells derive -0.010"),
 ("1.1.1/1.1.1/94.1.4", "The translation headline is a different configuration."),
 ("1.1.1/1.1.1/94.1.4", "The headline rows are the best of ten runs."),
 ("1.1.1/1.1.1/94.1.5", "Q340, THE HALTING SIGN."),
 ("1.1.1/1.1.1/94.1.5", "Q343, THE TENFOLD GAP."),
 ("1.1.1/1.1.1/94.1.5", "NOVELTY BY AUTHOR — Łukasz Kaiser: True +1, False +0, Unknown +10, Fiction +0."),
 ("1.1.1/1.1.1/94.1.6", "# 94.1.6 — Author check #84"),
 ("1.1.1/1.1.1/94.1.6", "no evidence on any of them"),
 ("1.1.1/1.1.1/94.2.1", "[synthesis] The book has filed nineteen papers of the loop country before this one"),
 ("1.1.1/1.1.1/94.2.2", "AT EXTENDED — the cluster's twentieth paper."),
 ("1.1.1/1.1.1/94.2.2", "Cluster J was weighed a twenty-third time, at length, and not joined."),
 ("1.1.1/1.1.1/94.2.2", "1.2.716 remains cluster J's only resident."),
 ("1.1.1/1.1.1/94.3.1", "'Universal Transformers', arXiv:1807.03819v3"),
 ("1.1.1/1.1.1/94.3.1", "thirty-five references classified entire by hand"),
]
fails = 0
for coord, marker in MARKERS:
    ok = flat(marker) in flat(live[coord])
    if not ok: fails += 1
    print(("PASS" if ok else "FAIL"), coord, "|", marker[:80])
print(f"\n{len(MARKERS)-fails}/{len(MARKERS)} markers present in the final build")
sys.exit(1 if fails else 0)
