#!/usr/bin/env python3
"""Build the Paper 096 mastery artifacts:
1. mastery-source.pre096.json — the P095 pre-source (87 entries)
   plus entry 88 appended from p097/texts/mastery88_text.txt,
   giving 88 entries.
2. mastery-push/mastery.phext — the P095 published mastery
   phext plus entry 89's scroll at 1.1.1/1.1.1/1.1.90, in the
   house's journal form. Entry 89's text is drawn from the
   LIVE Chapter 114 of the built tracker.
Verifies scroll count and the appended scroll's text after the
build. Mirrors build_mastery_p095.py."""
import json, sys
from pathlib import Path

sys.path.insert(0, str(Path.home() / "workspace" / "phext"))
sys.path.insert(0, str(Path.home() / "workspace" / "research-tracker" / "phextura"))
from parse_phext import parse  # noqa: E402
import convert as C  # noqa: E402

P97 = Path.home() / "workspace" / "thirst-quest" / "p097"
P98 = Path.home() / "workspace" / "thirst-quest" / "p098"

# 1. Pre-096 source: 87 entries + entry 88.
src = json.loads((P97 / "mastery-source.pre095.json").read_text())
assert len(src["entries"]) == 87, len(src["entries"])
src["entries"].append({
    "paper": "Characters, asymptotics and n-homology of Harish-Chandra modules",
    "arxiv": "Acta Mathematica 151 (1983), no. 1-2, 49-151 (the published paper; no arXiv form)",
    "date": "2026-11-25",
    "text": (P97 / "texts" / "mastery88_text.txt").read_text(),
})
(P98 / "mastery-source.pre096.json").write_text(json.dumps(src, indent=1))
print("pre096 source entries:", len(src["entries"]))

# 2. Mastery phext: append entry 89's scroll.
scrolls = {C.coord_tuple(c): t for c, t in parse(str(P97 / "mastery-push" / "mastery.phext"))}
print("p095 mastery scrolls:", len(scrolls))
coord = (1, 1, 1, 1, 1, 1, 1, 1, 90)
assert coord not in scrolls
entry_text = (P98 / "texts" / "mastery89_text.txt").read_text().rstrip() + "\n"
scroll = (
    "# Journal 89 — The restriction of admissible modules to parabolic subalgebras — J. T. Stafford and N. R. Wallach\n\n"
    "Paper: The restriction of admissible modules to parabolic subalgebras — J. T. Stafford and N. R. Wallach\n"
    "arXiv: Transactions of the American Mathematical Society 272 (1982), no. 1, 333-350 (the published paper; no arXiv form)\n"
    "Absorbed: 2026-11-25\n\n"
    + entry_text
)
scrolls[coord] = scroll
out = C.implode(scrolls)
dest = P98 / "mastery-push" / "mastery.phext"
dest.parent.mkdir(exist_ok=True)
dest.write_bytes(out)
print("wrote", dest, len(out), "bytes")

# Verify by reparse.
back = {C.coord_tuple(c): t for c, t in parse(str(dest))}
assert len(back) == len(scrolls) == 90, len(back)
assert back[coord].rstrip() == scroll.rstrip()
print("verified: 90 scrolls; entry 89 scroll round-trips")
