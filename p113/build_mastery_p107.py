#!/usr/bin/env python3
"""Build the Paper 107 mastery artifacts, mirroring build_mastery_p106.py:
1. mastery-source.pre107.json — the P106 pre-source (98 entries) plus
   entry 99 appended from p111/texts/mastery99_text.txt = 99 entries.
   (Entry 99's source id is its GitHub repo, the field carrying the
   work's source as its scroll's Source line states it.)
2. mastery-push/mastery.phext — the P106 published mastery phext plus
   entry 100's scroll at 1.1.1/1.1.1/1.1.101.
"""
import json, sys
from pathlib import Path
sys.path.insert(0, str(Path.home() / "workspace" / "phext"))
sys.path.insert(0, str(Path.home() / "workspace" / "research-tracker" / "phextura"))
from parse_phext import parse
import convert as C
P111 = Path.home() / "workspace" / "thirst-quest" / "p111"
P113 = Path.home() / "workspace" / "thirst-quest" / "p113"
src = json.loads((P111 / "mastery-source.pre106.json").read_text())
assert len(src["entries"]) == 98, len(src["entries"])
src["entries"].append({
    "paper": "Solved Conjectures in Combinatorics and Number Theory",
    "arxiv": "1337isnot1337/solved-conjectures",
    "date": "2026-11-26",
    "text": (P111 / "texts" / "mastery99_text.txt").read_text(),
})
(P113 / "mastery-source.pre107.json").write_text(json.dumps(src, indent=1))
print("pre107 source entries:", len(src["entries"]))
scrolls = {C.coord_tuple(c): t for c, t in parse(str(P111 / "mastery-push" / "mastery.phext"))}
print("p106 mastery scrolls:", len(scrolls))
coord = (1, 1, 1, 1, 1, 1, 1, 1, 101)
assert coord not in scrolls
entry_text = (P113 / "texts" / "mastery100_text.txt").read_text().rstrip() + "\n"
scroll = (
    "# Journal 100 — A Dimension-Free Bound on the FDR of the Benjamini-Hochberg Procedure under Slowly Decaying Gaussian Correlations — Shang & Guo\n\n"
    "Paper: A Dimension-Free Bound on the FDR of the Benjamini-Hochberg Procedure under Slowly Decaying Gaussian Correlations — Zuofeng Shang and Wenge Guo\n"
    "Source: arXiv:2611.32898v1 [math.ST]\n"
    "Absorbed: 2026-11-28\n\n"
    + entry_text
)
scrolls[coord] = scroll
out = C.implode(scrolls)
dest = P113 / "mastery-push" / "mastery.phext"
dest.parent.mkdir(exist_ok=True)
dest.write_bytes(out)
print("wrote", dest, len(out), "bytes")
back = {C.coord_tuple(c): t for c, t in parse(str(dest))}
assert len(back) == len(scrolls) == 101, len(back)
assert back[coord].rstrip() == scroll.rstrip()
print("verified: 101 scrolls; entry 100 scroll round-trips")
