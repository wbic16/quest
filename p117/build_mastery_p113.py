#!/usr/bin/env python3
"""Build the Paper 113 mastery artifacts, mirroring build_mastery_p111.py:
1. mastery-source.pre113.json — the P111 pre-source (102 entries) plus
   entry 103 appended from p117/texts/mastery103_text.txt = 103 entries.
2. mastery-push/mastery.phext — the P111 published mastery phext plus
   entry 103's scroll at 1.1.1/1.1.1/1.1.104 (coordinate index = entry+1,
   as entry 102 stands at .../1.1.103 in the p116 build).
"""
import json, sys
from pathlib import Path
sys.path.insert(0, str(Path.home() / "workspace" / "phext"))
sys.path.insert(0, str(Path.home() / "workspace" / "research-tracker" / "phextura"))
from parse_phext import parse
import convert as C
P116 = Path.home() / "workspace" / "thirst-quest" / "p116"
P117 = Path.home() / "workspace" / "thirst-quest" / "p117"
src = json.loads((P116 / "mastery-source.pre111.json").read_text())
assert len(src["entries"]) == 102, len(src["entries"])
src["entries"].append({
    "paper": "Uniform FDR consistency of the Benjamini-Hochberg procedure under Gaussian dependence",
    "arxiv": "2611.40273",
    "date": "2026-12-01",
    "text": (P117 / "texts" / "mastery103_text.txt").read_text(),
})
(P117 / "mastery-source.pre113.json").write_text(json.dumps(src, indent=1))
print("pre113 source entries:", len(src["entries"]))
scrolls = {C.coord_tuple(c): t for c, t in parse(str(P116 / "mastery-push" / "mastery.phext"))}
print("p111 mastery scrolls:", len(scrolls))
coord = (1, 1, 1, 1, 1, 1, 1, 1, 104)
assert coord not in scrolls
entry_text = (P117 / "texts" / "mastery103_text.txt").read_text().rstrip() + "\n"
scroll = (
    "# Journal 103 — Uniform FDR consistency of the Benjamini-Hochberg procedure under Gaussian dependence — Wei\n\n"
    "Paper: Uniform FDR consistency of the Benjamini-Hochberg procedure under Gaussian dependence — Zijian Wei\n"
    "Source: arXiv:2611.40273v1 [math.ST]\n"
    "Absorbed: 2026-12-01\n\n"
    + entry_text
)
scrolls[coord] = scroll
out = C.implode(scrolls)
dest = P117 / "mastery-push" / "mastery.phext"
dest.parent.mkdir(exist_ok=True)
dest.write_bytes(out)
print("wrote", dest, len(out), "bytes")
back = {C.coord_tuple(c): t for c, t in parse(str(dest))}
assert len(back) == len(scrolls) == 104, len(back)
assert back[coord].rstrip() == scroll.rstrip()
print("verified: 104 scrolls; entry 103 scroll round-trips")
