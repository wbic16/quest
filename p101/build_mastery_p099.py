#!/usr/bin/env python3
"""Build the Paper 099 mastery artifacts:
1. mastery-source.pre099.json — the P098 pre-source (90 entries)
   plus entry 91 appended from p100/texts/mastery91_text.txt,
   giving 91 entries.
2. mastery-push/mastery.phext — the P098 published mastery
   phext plus entry 92's scroll at 1.1.1/1.1.1/1.1.93, in the
   house's journal form. Entry 92's text is drawn from the
   LIVE Chapter 117 of the built tracker.
Verifies scroll count and the appended scroll's text after the
build. Mirrors build_mastery_p098.py."""
import json, sys
from pathlib import Path

sys.path.insert(0, str(Path.home() / "workspace" / "phext"))
sys.path.insert(0, str(Path.home() / "workspace" / "research-tracker" / "phextura"))
from parse_phext import parse  # noqa: E402
import convert as C  # noqa: E402

P100 = Path.home() / "workspace" / "thirst-quest" / "p100"
P101 = Path.home() / "workspace" / "thirst-quest" / "p101"

# 1. Pre-099 source: 90 entries + entry 91.
src = json.loads((P100 / "mastery-source.pre098.json").read_text())
assert len(src["entries"]) == 90, len(src["entries"])
src["entries"].append({
    "paper": "The restriction of admissible representations to n",
    "arxiv": "Mathematische Annalen 233 (1978), no. 3, 193-198 (the published paper; no arXiv form)",
    "date": "2026-11-25",
    "text": (P100 / "texts" / "mastery91_text.txt").read_text(),
})
(P101 / "mastery-source.pre099.json").write_text(json.dumps(src, indent=1))
print("pre099 source entries:", len(src["entries"]))

# 2. Mastery phext: append entry 92's scroll.
scrolls = {C.coord_tuple(c): t for c, t in parse(str(P100 / "mastery-push" / "mastery.phext"))}
print("p098 mastery scrolls:", len(scrolls))
coord = (1, 1, 1, 1, 1, 1, 1, 1, 93)
assert coord not in scrolls
entry_text = (P101 / "texts" / "mastery92_text.txt").read_text().rstrip() + "\n"
scroll = (
    "# Journal 92 — Groupes réductifs — A. Borel and J. Tits\n\n"
    "Paper: Groupes réductifs — A. Borel and J. Tits\n"
    "arXiv: Publications Mathématiques de l'IHÉS 27 (1965), 55-151 (the published paper; no arXiv form)\n"
    "Absorbed: 2026-11-25\n\n"
    + entry_text
)
scrolls[coord] = scroll
out = C.implode(scrolls)
dest = P101 / "mastery-push" / "mastery.phext"
dest.parent.mkdir(exist_ok=True)
dest.write_bytes(out)
print("wrote", dest, len(out), "bytes")

# Verify by reparse.
back = {C.coord_tuple(c): t for c, t in parse(str(dest))}
assert len(back) == len(scrolls) == 93, len(back)
assert back[coord].rstrip() == scroll.rstrip()
print("verified: 93 scrolls; entry 92 scroll round-trips")
