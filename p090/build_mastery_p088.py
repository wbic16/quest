#!/usr/bin/env python3
"""Build the Paper 088 mastery artifacts:
1. mastery-source.pre088.json — the P087 pre-source (79 entries)
   plus entry 80 appended from p089/texts/mastery80_text.txt.
2. mastery-push/mastery.phext — the P087 published mastery
   phext plus entry 81's scroll at 1.1.1/1.1.1/1.1.82, in the
   house's journal form. Entry 81's text is drawn from the
   LIVE Chapter 106 of the built tracker.
Verifies scroll count and the appended scroll's text after the
build. Mirrors build_mastery_p087.py."""
import json, sys
from pathlib import Path

sys.path.insert(0, str(Path.home() / "workspace" / "phext"))
sys.path.insert(0, str(Path.home() / "workspace" / "research-tracker" / "phextura"))
from parse_phext import parse  # noqa: E402
import convert as C  # noqa: E402

P89 = Path.home() / "workspace" / "thirst-quest" / "p089"
P90 = Path.home() / "workspace" / "thirst-quest" / "p090"

# 1. Pre-088 source: 79 entries + entry 80.
src = json.loads((P89 / "mastery-source.pre087.json").read_text())
assert len(src["entries"]) == 79, len(src["entries"])
src["entries"].append({
    "paper": "Schwartz functions on Nash manifolds",
    "arxiv": "arXiv:0704.2891v3",
    "date": "2026-11-25",
    "text": (P89 / "texts" / "mastery80_text.txt").read_text(),
})
(P90 / "mastery-source.pre088.json").write_text(json.dumps(src, indent=1))
print("pre088 source entries:", len(src["entries"]))

# 2. Mastery phext: append entry 81's scroll.
scrolls = {C.coord_tuple(c): t for c, t in parse(str(P89 / "mastery-push" / "mastery.phext"))}
print("p087 mastery scrolls:", len(scrolls))
coord = (1, 1, 1, 1, 1, 1, 1, 1, 82)
assert coord not in scrolls
entry_text = (P90 / "texts" / "mastery81_text.txt").read_text().rstrip() + "\n"
scroll = (
    "# Journal 81 — Unitary representations and complex analysis — David A. Vogan Jr.\n\n"
    "Paper: Unitary representations and complex analysis — David A. Vogan Jr.\n"
    "arXiv: Lecture Notes in Math. 1931, Springer, 2008, pp. 259-344 (author's final version of 2 January 2008)\n"
    "Absorbed: 2026-11-25\n\n"
    + entry_text
)
scrolls[coord] = scroll
out = C.implode(scrolls)
dest = P90 / "mastery-push" / "mastery.phext"
dest.parent.mkdir(exist_ok=True)
dest.write_bytes(out)
print("wrote", dest, len(out), "bytes")

# Verify by reparse.
back = {C.coord_tuple(c): t for c, t in parse(str(dest))}
assert len(back) == len(scrolls) == 82, len(back)
assert back[coord].rstrip() == scroll.rstrip()
print("verified: 82 scrolls; entry 81 scroll round-trips")
