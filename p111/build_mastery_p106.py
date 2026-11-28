#!/usr/bin/env python3
"""Build the Paper 106 mastery artifacts, mirroring build_mastery_p105.py:
1. mastery-source.pre106.json — the P105 pre-source (97 entries) plus
   entry 98 appended from p110/texts/mastery98_text.txt = 98 entries.
2. mastery-push/mastery.phext — the P105 published mastery phext plus
   entry 99's scroll at 1.1.1/1.1.1/1.1.100.
"""
import json, sys
from pathlib import Path
sys.path.insert(0, str(Path.home() / "workspace" / "phext"))
sys.path.insert(0, str(Path.home() / "workspace" / "research-tracker" / "phextura"))
from parse_phext import parse
import convert as C
P110 = Path.home() / "workspace" / "thirst-quest" / "p110"
P111 = Path.home() / "workspace" / "thirst-quest" / "p111"
src = json.loads((P110 / "mastery-source.pre105.json").read_text())
assert len(src["entries"]) == 97, len(src["entries"])
src["entries"].append({
    "paper": "Certifying a Sufficient Gaussian Dependence Regime for Learned Weighted FDR Control",
    "arxiv": "2611.33892",
    "date": "2026-11-26",
    "text": (P110 / "texts" / "mastery98_text.txt").read_text(),
})
(P111 / "mastery-source.pre106.json").write_text(json.dumps(src, indent=1))
print("pre106 source entries:", len(src["entries"]))
scrolls = {C.coord_tuple(c): t for c, t in parse(str(P110 / "mastery-push" / "mastery.phext"))}
print("p105 mastery scrolls:", len(scrolls))
coord = (1, 1, 1, 1, 1, 1, 1, 1, 100)
assert coord not in scrolls
entry_text = (P111 / "texts" / "mastery99_text.txt").read_text().rstrip() + "\n"
scroll = (
    "# Journal 99 — Solved Conjectures in Combinatorics and Number Theory — Davis and GPT-6.2 Astra\n\n"
    "Paper: Solved Conjectures in Combinatorics and Number Theory — Cinna Davis and GPT-6.2 Astra\n"
    "Source: github.com/1337isnot1337/solved-conjectures\n"
    "Absorbed: 2026-11-26\n\n"
    + entry_text
)
scrolls[coord] = scroll
out = C.implode(scrolls)
dest = P111 / "mastery-push" / "mastery.phext"
dest.parent.mkdir(exist_ok=True)
dest.write_bytes(out)
print("wrote", dest, len(out), "bytes")
back = {C.coord_tuple(c): t for c, t in parse(str(dest))}
assert len(back) == len(scrolls) == 100, len(back)
assert back[coord].rstrip() == scroll.rstrip()
print("verified: 100 scrolls; entry 99 scroll round-trips")
