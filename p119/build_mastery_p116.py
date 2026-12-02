#!/usr/bin/env python3
"""Build the Paper 116 mastery artifacts, mirroring build_mastery_p114.py:
1. mastery-source.pre116.json — the P114 pre-source (104 entries) plus
   entry 105 appended from p118/texts/mastery105_text.txt = 104 entries.
2. mastery-push/mastery.phext — the P114 published mastery phext plus
   entry 105's scroll at 1.1.1/1.1.1/1.1.105 (coordinate index = entry+1)."""
import json, sys
from pathlib import Path
sys.path.insert(0, str(Path.home() / "workspace" / "phext"))
sys.path.insert(0, str(Path.home() / "workspace" / "research-tracker" / "phextura"))
from parse_phext import parse
import convert as C
P118 = Path.home() / "workspace" / "thirst-quest" / "p118"
P119 = Path.home() / "workspace" / "thirst-quest" / "p119"
src = json.loads((P118 / "mastery-source.pre114.json").read_text())
assert len(src["entries"]) == 104, len(src["entries"])
src["entries"].append({
    "paper": "A six-cell counterexample to Wall's D(2) problem and its covers",
    "arxiv": "2612.00660",
    "date": "2026-12-02",
    "text": (P119 / "texts" / "mastery105_text.txt").read_text(),
})
(P119 / "mastery-source.pre116.json").write_text(json.dumps(src, indent=1))
print("pre116 source entries:", len(src["entries"]))
scrolls = {C.coord_tuple(c): t for c, t in parse(str(P118 / "mastery-push" / "mastery.phext"))}
print("p114 mastery scrolls:", len(scrolls))
coord = (1, 1, 1, 1, 1, 1, 1, 1, 106)
assert coord not in scrolls
entry_text = (P119 / "texts" / "mastery105_text.txt").read_text().rstrip() + "\n"
scroll = (
    "# Journal 105 — A six-cell counterexample to Wall's D(2) problem and its covers — Ivanov\n\n"
    "Paper: A six-cell counterexample to Wall's D(2) problem and its covers — S. V. Ivanov\n"
    "Source: arXiv:2612.00660v1 [math.AT]\n"
    "Absorbed: 2026-12-02\n\n"
    + entry_text
)
scrolls[coord] = scroll
out = C.implode(scrolls)
dest = P119 / "mastery-push" / "mastery.phext"
dest.parent.mkdir(exist_ok=True)
dest.write_bytes(out)
print("wrote", dest, len(out), "bytes")
back = {C.coord_tuple(c): t for c, t in parse(str(dest))}
assert len(back) == len(scrolls) == 106, len(back)
assert back[coord].rstrip() == scroll.rstrip()
print("verified: 106 scrolls; entry 105 scroll round-trips")
