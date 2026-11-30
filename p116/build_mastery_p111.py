#!/usr/bin/env python3
"""Build the Paper 111 mastery artifacts, mirroring build_mastery_p109.py:
1. mastery-source.pre111.json — the P109 pre-source (101 entries) plus
   entry 102 appended from p116/texts/mastery102_text.txt = 102 entries.
2. mastery-push/mastery.phext — the P109 published mastery phext plus
   entry 102's scroll at 1.1.1/1.1.1/1.1.103 (coordinate index = entry+1,
   as entry 101 stands at .../1.1.102 in the p114 build).
"""
import json, sys
from pathlib import Path
sys.path.insert(0, str(Path.home() / "workspace" / "phext"))
sys.path.insert(0, str(Path.home() / "workspace" / "research-tracker" / "phextura"))
from parse_phext import parse
import convert as C
P114 = Path.home() / "workspace" / "thirst-quest" / "p114"
P116 = Path.home() / "workspace" / "thirst-quest" / "p116"
src = json.loads((P114 / "mastery-source.pre109.json").read_text())
assert len(src["entries"]) == 101, len(src["entries"])
src["entries"].append({
    "paper": "Optimal recovery from moments and polynomial-time density estimation for Gaussian location mixtures",
    "arxiv": "2611.36890",
    "date": "2026-11-30",
    "text": (P116 / "texts" / "mastery102_text.txt").read_text(),
})
(P116 / "mastery-source.pre111.json").write_text(json.dumps(src, indent=1))
print("pre111 source entries:", len(src["entries"]))
scrolls = {C.coord_tuple(c): t for c, t in parse(str(P114 / "mastery-push" / "mastery.phext"))}
print("p109 mastery scrolls:", len(scrolls))
coord = (1, 1, 1, 1, 1, 1, 1, 1, 103)
assert coord not in scrolls
entry_text = (P116 / "texts" / "mastery102_text.txt").read_text().rstrip() + "\n"
scroll = (
    "# Journal 102 — Optimal recovery from moments and polynomial-time density estimation for Gaussian location mixtures — Tuan & Hiep\n\n"
    "Paper: Optimal recovery from moments and polynomial-time density estimation for Gaussian location mixtures — Do Ngoc Tuan and Dao Quang Hiep\n"
    "Source: arXiv:2611.36890v1 [math.ST]\n"
    "Absorbed: 2026-11-30\n\n"
    + entry_text
)
scrolls[coord] = scroll
out = C.implode(scrolls)
dest = P116 / "mastery-push" / "mastery.phext"
dest.parent.mkdir(exist_ok=True)
dest.write_bytes(out)
print("wrote", dest, len(out), "bytes")
back = {C.coord_tuple(c): t for c, t in parse(str(dest))}
assert len(back) == len(scrolls) == 103, len(back)
assert back[coord].rstrip() == scroll.rstrip()
print("verified: 103 scrolls; entry 102 scroll round-trips")
