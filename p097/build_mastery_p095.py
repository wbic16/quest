#!/usr/bin/env python3
"""Build the Paper 095 mastery artifacts:
1. mastery-source.pre095.json — the P094 pre-source (86 entries)
   plus entry 87 appended from p096/texts/mastery87_text.txt,
   giving 87 entries.
2. mastery-push/mastery.phext — the P094 published mastery
   phext plus entry 88's scroll at 1.1.1/1.1.1/1.1.89, in the
   house's journal form. Entry 88's text is drawn from the
   LIVE Chapter 113 of the built tracker.
Verifies scroll count and the appended scroll's text after the
build. Mirrors build_mastery_p094.py."""
import json, sys
from pathlib import Path

sys.path.insert(0, str(Path.home() / "workspace" / "phext"))
sys.path.insert(0, str(Path.home() / "workspace" / "research-tracker" / "phextura"))
from parse_phext import parse  # noqa: E402
import convert as C  # noqa: E402

P96 = Path.home() / "workspace" / "thirst-quest" / "p096"
P97 = Path.home() / "workspace" / "thirst-quest" / "p097"

# 1. Pre-095 source: 86 entries + entry 87.
src = json.loads((P96 / "mastery-source.pre094.json").read_text())
assert len(src["entries"]) == 86, len(src["entries"])
src["entries"].append({
    "paper": "Real Reductive Groups I",
    "arxiv": "Pure and Applied Mathematics 132, Academic Press, 1988 (the published book; no arXiv form)",
    "date": "2026-11-25",
    "text": (P96 / "texts" / "mastery87_text.txt").read_text(),
})
(P97 / "mastery-source.pre095.json").write_text(json.dumps(src, indent=1))
print("pre095 source entries:", len(src["entries"]))

# 2. Mastery phext: append entry 88's scroll.
scrolls = {C.coord_tuple(c): t for c, t in parse(str(P96 / "mastery-push" / "mastery.phext"))}
print("p094 mastery scrolls:", len(scrolls))
coord = (1, 1, 1, 1, 1, 1, 1, 1, 89)
assert coord not in scrolls
entry_text = (P97 / "texts" / "mastery88_text.txt").read_text().rstrip() + "\n"
scroll = (
    "# Journal 88 — Characters, asymptotics and n-homology of Harish-Chandra modules — Henryk Hecht and Wilfried Schmid\n\n"
    "Paper: Characters, asymptotics and n-homology of Harish-Chandra modules — Henryk Hecht and Wilfried Schmid\n"
    "arXiv: Acta Mathematica 151 (1983), no. 1-2, 49-151 (the published paper; no arXiv form)\n"
    "Absorbed: 2026-11-25\n\n"
    + entry_text
)
scrolls[coord] = scroll
out = C.implode(scrolls)
dest = P97 / "mastery-push" / "mastery.phext"
dest.parent.mkdir(exist_ok=True)
dest.write_bytes(out)
print("wrote", dest, len(out), "bytes")

# Verify by reparse.
back = {C.coord_tuple(c): t for c, t in parse(str(dest))}
assert len(back) == len(scrolls) == 89, len(back)
assert back[coord].rstrip() == scroll.rstrip()
print("verified: 89 scrolls; entry 88 scroll round-trips")
