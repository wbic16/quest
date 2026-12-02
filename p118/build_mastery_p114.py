#!/usr/bin/env python3
"""Build the Paper 114 mastery artifacts, mirroring build_mastery_p113.py:
1. mastery-source.pre114.json — the P113 pre-source (103 entries) plus
   entry 104 appended from p118/texts/mastery104_text.txt = 104 entries.
2. mastery-push/mastery.phext — the P113 published mastery phext plus
   entry 104's scroll at 1.1.1/1.1.1/1.1.105 (coordinate index = entry+1)."""
import json, sys
from pathlib import Path
sys.path.insert(0, str(Path.home() / "workspace" / "phext"))
sys.path.insert(0, str(Path.home() / "workspace" / "research-tracker" / "phextura"))
from parse_phext import parse
import convert as C
P117 = Path.home() / "workspace" / "thirst-quest" / "p117"
P118 = Path.home() / "workspace" / "thirst-quest" / "p118"
src = json.loads((P117 / "mastery-source.pre113.json").read_text())
assert len(src["entries"]) == 103, len(src["entries"])
src["entries"].append({
    "paper": "PocketRL: Training a 7B Language Model with Reinforcement Learning on One RTX 5090",
    "arxiv": "2611.37942",
    "date": "2026-12-01",
    "text": (P118 / "texts" / "mastery104_text.txt").read_text(),
})
(P118 / "mastery-source.pre114.json").write_text(json.dumps(src, indent=1))
print("pre114 source entries:", len(src["entries"]))
scrolls = {C.coord_tuple(c): t for c, t in parse(str(P117 / "mastery-push" / "mastery.phext"))}
print("p113 mastery scrolls:", len(scrolls))
coord = (1, 1, 1, 1, 1, 1, 1, 1, 105)
assert coord not in scrolls
entry_text = (P118 / "texts" / "mastery104_text.txt").read_text().rstrip() + "\n"
scroll = (
    "# Journal 104 — PocketRL: Training a 7B Language Model with Reinforcement Learning on One RTX 5090 — Chung & Du\n\n"
    "Paper: PocketRL: Training a 7B Language Model with Reinforcement Learning on One RTX 5090 — Stephen Chung and Wenyu Du\n"
    "Source: arXiv:2611.37942v1 [cs.LG]\n"
    "Absorbed: 2026-12-01\n\n"
    + entry_text
)
scrolls[coord] = scroll
out = C.implode(scrolls)
dest = P118 / "mastery-push" / "mastery.phext"
dest.parent.mkdir(exist_ok=True)
dest.write_bytes(out)
print("wrote", dest, len(out), "bytes")
back = {C.coord_tuple(c): t for c, t in parse(str(dest))}
assert len(back) == len(scrolls) == 105, len(back)
assert back[coord].rstrip() == scroll.rstrip()
print("verified: 105 scrolls; entry 104 scroll round-trips")
