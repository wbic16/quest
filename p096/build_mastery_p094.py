#!/usr/bin/env python3
"""Build the Paper 094 mastery artifacts:
1. mastery-source.pre094.json — the P093 pre-source (85 entries)
   plus entry 86 appended from p095/texts/mastery86_text.txt,
   giving 86 entries.
2. mastery-push/mastery.phext — the P093 published mastery
   phext plus entry 87's scroll at 1.1.1/1.1.1/1.1.88, in the
   house's journal form. Entry 87's text is drawn from the
   LIVE Chapter 112 of the built tracker.
Verifies scroll count and the appended scroll's text after the
build. Mirrors build_mastery_p093.py."""
import json, sys
from pathlib import Path

sys.path.insert(0, str(Path.home() / "workspace" / "phext"))
sys.path.insert(0, str(Path.home() / "workspace" / "research-tracker" / "phextura"))
from parse_phext import parse  # noqa: E402
import convert as C  # noqa: E402

P95 = Path.home() / "workspace" / "thirst-quest" / "p095"
P96 = Path.home() / "workspace" / "thirst-quest" / "p096"

# 1. Pre-094 source: 85 entries + entry 86.
src = json.loads((P95 / "mastery-source.pre093.json").read_text())
assert len(src["entries"]) == 85, len(src["entries"])
src["entries"].append({
    "paper": "Canonical Extensions of Harish-Chandra Modules to Representations of G",
    "arxiv": "Canadian Journal of Mathematics 41 (1989), no. 3, 385-438 (the published paper; no arXiv form)",
    "date": "2026-11-25",
    "text": (P95 / "texts" / "mastery86_text.txt").read_text(),
})
(P96 / "mastery-source.pre094.json").write_text(json.dumps(src, indent=1))
print("pre094 source entries:", len(src["entries"]))

# 2. Mastery phext: append entry 87's scroll.
scrolls = {C.coord_tuple(c): t for c, t in parse(str(P95 / "mastery-push" / "mastery.phext"))}
print("p093 mastery scrolls:", len(scrolls))
coord = (1, 1, 1, 1, 1, 1, 1, 1, 88)
assert coord not in scrolls
entry_text = (P96 / "texts" / "mastery87_text.txt").read_text().rstrip() + "\n"
scroll = (
    "# Journal 87 — Real Reductive Groups I — Nolan R. Wallach\n\n"
    "Paper: Real Reductive Groups I — Nolan R. Wallach\n"
    "arXiv: Pure and Applied Mathematics 132, Academic Press, 1988 (the published book; no arXiv form)\n"
    "Absorbed: 2026-11-25\n\n"
    + entry_text
)
scrolls[coord] = scroll
out = C.implode(scrolls)
dest = P96 / "mastery-push" / "mastery.phext"
dest.parent.mkdir(exist_ok=True)
dest.write_bytes(out)
print("wrote", dest, len(out), "bytes")

# Verify by reparse.
back = {C.coord_tuple(c): t for c, t in parse(str(dest))}
assert len(back) == len(scrolls) == 88, len(back)
assert back[coord].rstrip() == scroll.rstrip()
print("verified: 88 scrolls; entry 87 scroll round-trips")
