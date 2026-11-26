#!/usr/bin/env python3
"""Build the Paper 105 mastery artifacts, mirroring build_mastery_p104.py:
1. mastery-source.pre105.json — the P104 pre-source (96 entries) plus
   entry 97 appended from p109/texts/mastery97_text.txt = 97 entries.
2. mastery-push/mastery.phext — the P104 published mastery phext plus
   entry 98's scroll at 1.1.1/1.1.1/1.1.99.
"""
import json, sys
from pathlib import Path
sys.path.insert(0, str(Path.home() / "workspace" / "phext"))
sys.path.insert(0, str(Path.home() / "workspace" / "research-tracker" / "phextura"))
from parse_phext import parse
import convert as C
P109 = Path.home() / "workspace" / "thirst-quest" / "p109"
P110 = Path.home() / "workspace" / "thirst-quest" / "p110"
src = json.loads((P109 / "mastery-source.pre104.json").read_text())
assert len(src["entries"]) == 96, len(src["entries"])
src["entries"].append({
    "paper": "An algebraic quantization of gravity from the null cone",
    "arxiv": "2611.34924",
    "date": "2026-11-26",
    "text": (P109 / "texts" / "mastery97_text.txt").read_text(),
})
(P110 / "mastery-source.pre105.json").write_text(json.dumps(src, indent=1))
print("pre105 source entries:", len(src["entries"]))
scrolls = {C.coord_tuple(c): t for c, t in parse(str(P109 / "mastery-push" / "mastery.phext"))}
print("p104 mastery scrolls:", len(scrolls))
coord = (1, 1, 1, 1, 1, 1, 1, 1, 99)
assert coord not in scrolls
entry_text = (P110 / "texts" / "mastery98_text.txt").read_text().rstrip() + "\n"
scroll = (
    "# Journal 98 — Certifying a Sufficient Gaussian Dependence Regime for Learned Weighted FDR Control — Oh\n\n"
    "Paper: Certifying a Sufficient Gaussian Dependence Regime for Learned Weighted FDR Control — Soyeong Oh\n"
    "Source: arXiv:2611.33892v1 [math.ST]\n"
    "Absorbed: 2026-11-26\n\n"
    + entry_text
)
scrolls[coord] = scroll
out = C.implode(scrolls)
dest = P110 / "mastery-push" / "mastery.phext"
dest.parent.mkdir(exist_ok=True)
dest.write_bytes(out)
print("wrote", dest, len(out), "bytes")
back = {C.coord_tuple(c): t for c, t in parse(str(dest))}
assert len(back) == len(scrolls) == 99, len(back)
assert back[coord].rstrip() == scroll.rstrip()
print("verified: 99 scrolls; entry 98 scroll round-trips")
