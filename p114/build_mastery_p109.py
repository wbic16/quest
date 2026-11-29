#!/usr/bin/env python3
"""Build the Paper 109 mastery artifacts, mirroring build_mastery_p107.py:
1. mastery-source.pre109.json — the P107 pre-source (100 entries) plus
   entry 101 appended from p114/texts/mastery101_text.txt = 101 entries.
2. mastery-push/mastery.phext — the P107 published mastery phext plus
   entry 101's scroll at 1.1.1/1.1.1/1.1.102 (coordinate index = entry+1,
   as entry 100 stands at .../1.1.101 in the p113 build).
"""
import json, sys
from pathlib import Path
sys.path.insert(0, str(Path.home() / "workspace" / "phext"))
sys.path.insert(0, str(Path.home() / "workspace" / "research-tracker" / "phextura"))
from parse_phext import parse
import convert as C
P113 = Path.home() / "workspace" / "thirst-quest" / "p113"
P114 = Path.home() / "workspace" / "thirst-quest" / "p114"
src = json.loads((P113 / "mastery-source.pre107.json").read_text())
assert len(src["entries"]) == 99, len(src["entries"])
src["entries"].append({
    "paper": "A Dimension-Free Bound on the FDR of the Benjamini-Hochberg Procedure under Slowly Decaying Gaussian Correlations",
    "arxiv": "2611.32898",
    "date": "2026-11-28",
    "text": (P113 / "texts" / "mastery100_text.txt").read_text(),
})
src["entries"].append({
    "paper": "Sliding-Window Detection of Hidden Regimes under Stochastic Switching",
    "arxiv": "2611.34905",
    "date": "2026-11-29",
    "text": (P114 / "texts" / "mastery101_text.txt").read_text(),
})
(P114 / "mastery-source.pre109.json").write_text(json.dumps(src, indent=1))
print("pre109 source entries:", len(src["entries"]))
scrolls = {C.coord_tuple(c): t for c, t in parse(str(P113 / "mastery-push" / "mastery.phext"))}
print("p107 mastery scrolls:", len(scrolls))
coord = (1, 1, 1, 1, 1, 1, 1, 1, 102)
assert coord not in scrolls
entry_text = (P114 / "texts" / "mastery101_text.txt").read_text().rstrip() + "\n"
scroll = (
    "# Journal 101 — Sliding-Window Detection of Hidden Regimes under Stochastic Switching — Pambukyan & Nersisyan\n\n"
    "Paper: Sliding-Window Detection of Hidden Regimes under Stochastic Switching — Arina Pambukyan and Hayk Nersisyan\n"
    "Source: arXiv:2611.34905v1 [math.PR]\n"
    "Absorbed: 2026-11-29\n\n"
    + entry_text
)
scrolls[coord] = scroll
out = C.implode(scrolls)
dest = P114 / "mastery-push" / "mastery.phext"
dest.parent.mkdir(exist_ok=True)
dest.write_bytes(out)
print("wrote", dest, len(out), "bytes")
back = {C.coord_tuple(c): t for c, t in parse(str(dest))}
assert len(back) == len(scrolls) == 102, len(back)
assert back[coord].rstrip() == scroll.rstrip()
print("verified: 102 scrolls; entry 101 scroll round-trips")
