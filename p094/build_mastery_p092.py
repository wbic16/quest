#!/usr/bin/env python3
"""Build the Paper 092 mastery artifacts:
1. mastery-source.pre092.json — the P091 pre-source (83 entries)
   plus entry 84 appended from p093/texts/mastery84_text.txt,
   giving 84 entries.
2. mastery-push/mastery.phext — the P091 published mastery
   phext plus entry 85's scroll at 1.1.1/1.1.1/1.1.86, in the
   house's journal form. Entry 85's text is drawn from the
   LIVE Chapter 110 of the built tracker.
Verifies scroll count and the appended scroll's text after the
build. Mirrors build_mastery_p091.py."""
import json, sys
from pathlib import Path

sys.path.insert(0, str(Path.home() / "workspace" / "phext"))
sys.path.insert(0, str(Path.home() / "workspace" / "research-tracker" / "phextura"))
from parse_phext import parse  # noqa: E402
import convert as C  # noqa: E402

P93 = Path.home() / "workspace" / "thirst-quest" / "p093"
P94 = Path.home() / "workspace" / "thirst-quest" / "p094"

# 1. Pre-092 source: 83 entries + entry 84.
src = json.loads((P93 / "mastery-source.pre091.json").read_text())
assert len(src["entries"]) == 83, len(src["entries"])
src["entries"].append({
    "paper": "Real Reductive Groups II",
    "arxiv": "Pure and Applied Mathematics 132-II, Academic Press, 1992 (the published book; no arXiv form)",
    "date": "2026-11-25",
    "text": (P93 / "texts" / "mastery84_text.txt").read_text(),
})
(P94 / "mastery-source.pre092.json").write_text(json.dumps(src, indent=1))
print("pre092 source entries:", len(src["entries"]))

# 2. Mastery phext: append entry 85's scroll.
scrolls = {C.coord_tuple(c): t for c, t in parse(str(P93 / "mastery-push" / "mastery.phext"))}
print("p091 mastery scrolls:", len(scrolls))
coord = (1, 1, 1, 1, 1, 1, 1, 1, 86)
assert coord not in scrolls
entry_text = (P94 / "texts" / "mastery85_text.txt").read_text().rstrip() + "\n"
scroll = (
    "# Journal 85 — Representations of Nilpotent Lie Groups and Their Applications — Lawrence J. Corwin and Frederick P. Greenleaf\n\n"
    "Paper: Representations of Nilpotent Lie Groups and Their Applications. Part I: Basic Theory and Examples — Lawrence J. Corwin and Frederick P. Greenleaf\n"
    "arXiv: Cambridge Studies in Advanced Mathematics 18, Cambridge University Press, 1990 (the published book; no arXiv form)\n"
    "Absorbed: 2026-11-25\n\n"
    + entry_text
)
scrolls[coord] = scroll
out = C.implode(scrolls)
dest = P94 / "mastery-push" / "mastery.phext"
dest.parent.mkdir(exist_ok=True)
dest.write_bytes(out)
print("wrote", dest, len(out), "bytes")

# Verify by reparse.
back = {C.coord_tuple(c): t for c, t in parse(str(dest))}
assert len(back) == len(scrolls) == 86, len(back)
assert back[coord].rstrip() == scroll.rstrip()
print("verified: 86 scrolls; entry 85 scroll round-trips")
