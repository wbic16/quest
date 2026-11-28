#!/usr/bin/env python3
"""Build the Paper 091 mastery artifacts:
1. mastery-source.pre091.json — the P090 pre-source (82 entries)
   plus entry 83 appended from p092/texts/mastery83_text.txt,
   giving 83 entries.
2. mastery-push/mastery.phext — the P090 published mastery
   phext plus entry 84's scroll at 1.1.1/1.1.1/1.1.85, in the
   house's journal form. Entry 84's text is drawn from the
   LIVE Chapter 109 of the built tracker.
Verifies scroll count and the appended scroll's text after the
build. Mirrors build_mastery_p090.py."""
import json, sys
from pathlib import Path

sys.path.insert(0, str(Path.home() / "workspace" / "phext"))
sys.path.insert(0, str(Path.home() / "workspace" / "research-tracker" / "phextura"))
from parse_phext import parse  # noqa: E402
import convert as C  # noqa: E402

P92 = Path.home() / "workspace" / "thirst-quest" / "p092"
P93 = Path.home() / "workspace" / "thirst-quest" / "p093"

# 1. Pre-091 source: 82 entries + entry 83.
src = json.loads((P92 / "mastery-source.pre090.json").read_text())
assert len(src["entries"]) == 82, len(src["entries"])
src["entries"].append({
    "paper": "A remark on Casselman's comparison theorem",
    "arxiv": "Progr. Math. 158, Birkhauser, 1998, pp. 139-146 (the published proceedings chapter; no arXiv form)",
    "date": "2026-11-25",
    "text": (P92 / "texts" / "mastery83_text.txt").read_text(),
})
(P93 / "mastery-source.pre091.json").write_text(json.dumps(src, indent=1))
print("pre091 source entries:", len(src["entries"]))

# 2. Mastery phext: append entry 84's scroll.
scrolls = {C.coord_tuple(c): t for c, t in parse(str(P92 / "mastery-push" / "mastery.phext"))}
print("p090 mastery scrolls:", len(scrolls))
coord = (1, 1, 1, 1, 1, 1, 1, 1, 85)
assert coord not in scrolls
entry_text = (P93 / "texts" / "mastery84_text.txt").read_text().rstrip() + "\n"
scroll = (
    "# Journal 84 — Real Reductive Groups II — Nolan R. Wallach\n\n"
    "Paper: Real Reductive Groups II — Nolan R. Wallach\n"
    "arXiv: Pure and Applied Mathematics 132-II, Academic Press, 1992 (the published book; no arXiv form)\n"
    "Absorbed: 2026-11-25\n\n"
    + entry_text
)
scrolls[coord] = scroll
out = C.implode(scrolls)
dest = P93 / "mastery-push" / "mastery.phext"
dest.parent.mkdir(exist_ok=True)
dest.write_bytes(out)
print("wrote", dest, len(out), "bytes")

# Verify by reparse.
back = {C.coord_tuple(c): t for c, t in parse(str(dest))}
assert len(back) == len(scrolls) == 85, len(back)
assert back[coord].rstrip() == scroll.rstrip()
print("verified: 85 scrolls; entry 84 scroll round-trips")
