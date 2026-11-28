#!/usr/bin/env python3
"""Build the Paper 093 mastery artifacts:
1. mastery-source.pre093.json — the P092 pre-source (84 entries)
   plus entry 85 appended from p094/texts/mastery85_text.txt,
   giving 85 entries.
2. mastery-push/mastery.phext — the P092 published mastery
   phext plus entry 86's scroll at 1.1.1/1.1.1/1.1.87, in the
   house's journal form. Entry 86's text is drawn from the
   LIVE Chapter 111 of the built tracker.
Verifies scroll count and the appended scroll's text after the
build. Mirrors build_mastery_p092.py."""
import json, sys
from pathlib import Path

sys.path.insert(0, str(Path.home() / "workspace" / "phext"))
sys.path.insert(0, str(Path.home() / "workspace" / "research-tracker" / "phextura"))
from parse_phext import parse  # noqa: E402
import convert as C  # noqa: E402

P94 = Path.home() / "workspace" / "thirst-quest" / "p094"
P95 = Path.home() / "workspace" / "thirst-quest" / "p095"

# 1. Pre-093 source: 84 entries + entry 85.
src = json.loads((P94 / "mastery-source.pre092.json").read_text())
assert len(src["entries"]) == 84, len(src["entries"])
src["entries"].append({
    "paper": "Representations of Nilpotent Lie Groups and Their Applications. Part I: Basic Theory and Examples",
    "arxiv": "Cambridge Studies in Advanced Mathematics 18, Cambridge University Press, 1990 (the published book; no arXiv form)",
    "date": "2026-11-25",
    "text": (P94 / "texts" / "mastery85_text.txt").read_text(),
})
(P95 / "mastery-source.pre093.json").write_text(json.dumps(src, indent=1))
print("pre093 source entries:", len(src["entries"]))

# 2. Mastery phext: append entry 86's scroll.
scrolls = {C.coord_tuple(c): t for c, t in parse(str(P94 / "mastery-push" / "mastery.phext"))}
print("p092 mastery scrolls:", len(scrolls))
coord = (1, 1, 1, 1, 1, 1, 1, 1, 87)
assert coord not in scrolls
entry_text = (P95 / "texts" / "mastery86_text.txt").read_text().rstrip() + "\n"
scroll = (
    "# Journal 86 — Canonical Extensions of Harish-Chandra Modules to Representations of G — William Casselman\n\n"
    "Paper: Canonical Extensions of Harish-Chandra Modules to Representations of G — William Casselman\n"
    "arXiv: Canadian Journal of Mathematics 41 (1989), no. 3, 385-438 (the published paper; no arXiv form)\n"
    "Absorbed: 2026-11-25\n\n"
    + entry_text
)
scrolls[coord] = scroll
out = C.implode(scrolls)
dest = P95 / "mastery-push" / "mastery.phext"
dest.parent.mkdir(exist_ok=True)
dest.write_bytes(out)
print("wrote", dest, len(out), "bytes")

# Verify by reparse.
back = {C.coord_tuple(c): t for c, t in parse(str(dest))}
assert len(back) == len(scrolls) == 87, len(back)
assert back[coord].rstrip() == scroll.rstrip()
print("verified: 87 scrolls; entry 86 scroll round-trips")
