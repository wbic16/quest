#!/usr/bin/env python3
"""Build the Paper 101 mastery artifacts:
1. mastery-source.pre101.json — the P100 pre-source (92 entries)
   plus entry 93 appended from p102/texts/mastery93_text.txt,
   giving 93 entries.
2. mastery-push/mastery.phext — the P100 published mastery
   phext plus entry 94's scroll at 1.1.1/1.1.1/1.1.95, in the
   house's journal form. Entry 94's text is drawn from the
   LIVE Chapter 119 of the built tracker.
Verifies scroll count and the appended scroll's text after the
build. Mirrors build_mastery_p100.py."""
import json, sys
from pathlib import Path

sys.path.insert(0, str(Path.home() / "workspace" / "phext"))
sys.path.insert(0, str(Path.home() / "workspace" / "research-tracker" / "phextura"))
from parse_phext import parse  # noqa: E402
import convert as C  # noqa: E402

P102 = Path.home() / "workspace" / "thirst-quest" / "p102"
P106 = Path.home() / "workspace" / "thirst-quest" / "p106"

# 1. Pre-101 source: 92 entries + entry 93.
src = json.loads((P102 / "mastery-source.pre100.json").read_text())
assert len(src["entries"]) == 92, len(src["entries"])
src["entries"].append({
    "paper": "Canonical Bernstein-Zelevinsky Filtration and Casselman's Comparison Conjecture",
    "arxiv": "2606.12288",
    "date": "2026-11-25",
    "text": (P102 / "texts" / "mastery93_text.txt").read_text(),
})
(P106 / "mastery-source.pre101.json").write_text(json.dumps(src, indent=1))
print("pre101 source entries:", len(src["entries"]))

# 2. Mastery phext: append entry 94's scroll.
scrolls = {C.coord_tuple(c): t for c, t in parse(str(P102 / "mastery-push" / "mastery.phext"))}
print("p100 mastery scrolls:", len(scrolls))
coord = (1, 1, 1, 1, 1, 1, 1, 1, 95)
assert coord not in scrolls
entry_text = (P106 / "texts" / "mastery94_text.txt").read_text().rstrip() + "\n"
scroll = (
    "# Journal 94 — Ergodicity, CLT and asymptotic maximum of the Airy_1 process — Fei Pu\n\n"
    "Paper: Ergodicity, CLT and asymptotic maximum of the Airy_1 process — Fei Pu\n"
    "arXiv: 2311.11217\n"
    "Absorbed: 2026-11-25\n\n"
    + entry_text
)
scrolls[coord] = scroll
out = C.implode(scrolls)
dest = P106 / "mastery-push" / "mastery.phext"
dest.parent.mkdir(exist_ok=True)
dest.write_bytes(out)
print("wrote", dest, len(out), "bytes")

# Verify by reparse.
back = {C.coord_tuple(c): t for c, t in parse(str(dest))}
assert len(back) == len(scrolls) == 95, len(back)
assert back[coord].rstrip() == scroll.rstrip()
print("verified: 95 scrolls; entry 94 scroll round-trips")
