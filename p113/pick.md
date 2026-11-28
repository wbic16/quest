# Paper 107 (history fallback) — the pick

Run: THIRST FOR KNOWLEDGE daily quest, 2026-11-28, HISTORY FALLBACK — first application of Will's standing rule (2026-11-28 07:54 CST): "pick from history when no new papers are available." The scheduled 06:44 run found no new arXiv math listings (list still dated Thu 26 Nov 2026; scan at ~/workspace/thirst-quest/scans/2026-11-28.md). Nothing was picked from the stale listings.

## Pick

**arXiv:2611.32898 — Zuofeng Shang & Wenge Guo, "A Dimension-Free Bound on the FDR of the Benjamini-Hochberg Procedure under Slowly Decaying Gaussian Correlations"** (math.ST, submitted 24 Nov 2026, CC BY 4.0). Files as **Paper 107, Chapter 125**.

History source: **(1) deferred picks in past scan records** — the 2026-11-25 scan's deferred would-be pick (scan line 68), deferred solely because that day's run was blocked by a concurrent integration, never on merit.

Verified first-hand before sealing (2026-11-28):
- Not in the book: `grep -c 2611.32898 build_research_phext.py` = 0; no seal for it in predictions.jsonl.
- Abstract read first-hand at arxiv.org/abs/2611.32898; matches the scan record's account entire.
- Crisp: a stated theorem — if correlations decay at least as fast as (log distance)^-(1+ε), ε>0, BH's FDR ≤ nominal level × a dimension-free factor growing only polylogarithmically as the level decreases; both one- and two-sided tests; correlations of both signs; no knowledge of the correlations used. Key tool: truncated Hermite expansion of exceedance indicators.
- Cluster proximity: cluster O (the BH/FDR country founded by Papers 024/026, extended by Paper 105's Gaussian-dependence certification). Measurable delta: dependence-structure FDR control for the *original* BH — Paper 024 filed BH on weighted conformal p-values, Paper 105 certified regimes for *learned weighted* BH; neither prices plain BH under a decaying-correlation class. Not a near-duplicate.

## Alternatives weighed

- **Frontier pool (source 2)** — the book's 1,141 would-be ranks. Not individually weighed: the deferred pick dominates on the quest criteria — it was already selected as the would-be pick under those criteria by the 2026-11-25 scan, and its cluster (O) is the book's freshest ground (extended two days ago by Paper 105).
- **Reference queue rank 77 (source 3)** — the Ferrari & Liu 2024 mention (arXiv:2402.10661, Paper 101's reference [18]), representation-theory ground (cluster AR). Weighed and passed over: the deferred pick has strictly higher cluster proximity to the book's active frontier and was deferred by circumstance, not by failing the bar; the queue keeps.
