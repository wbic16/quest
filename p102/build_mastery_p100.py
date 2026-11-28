#!/usr/bin/env python3
"""Build the Paper 100 mastery artifacts:
1. mastery-source.pre100.json — the P099 pre-source (91 entries)
   plus entry 92 appended from p101/texts/mastery92_text.txt,
   giving 92 entries.
2. mastery-push/mastery.phext — the P099 published mastery
   phext plus entry 93's scroll at 1.1.1/1.1.1/1.1.94, in the
   house's journal form. Entry 93's text is drawn from the
   LIVE Chapter 118 of the built tracker.
Verifies scroll count and the appended scroll's text after the
build. Mirrors build_mastery_p099.py."""
import json, sys
from pathlib import Path

sys.path.insert(0, str(Path.home() / "workspace" / "phext"))
sys.path.insert(0, str(Path.home() / "workspace" / "research-tracker" / "phextura"))
from parse_phext import parse  # noqa: E402
import convert as C  # noqa: E402

P101 = Path.home() / "workspace" / "thirst-quest" / "p101"
P102 = Path.home() / "workspace" / "thirst-quest" / "p102"

# 1. Pre-100 source: 91 entries + entry 92.
src = json.loads((P101 / "mastery-source.pre099.json").read_text())
assert len(src["entries"]) == 91, len(src["entries"])
src["entries"].append({
    "paper": "Groupes réductifs",
    "arxiv": "Publications Mathématiques de l'IHÉS 27 (1965), 55-151 (the published paper; no arXiv form)",
    "date": "2026-11-25",
    "text": (P101 / "texts" / "mastery92_text.txt").read_text(),
})
(P102 / "mastery-source.pre100.json").write_text(json.dumps(src, indent=1))
print("pre100 source entries:", len(src["entries"]))

# 2. Mastery phext: append entry 93's scroll.
scrolls = {C.coord_tuple(c): t for c, t in parse(str(P101 / "mastery-push" / "mastery.phext"))}
print("p099 mastery scrolls:", len(scrolls))
coord = (1, 1, 1, 1, 1, 1, 1, 1, 94)
assert coord not in scrolls
entry_text = (P102 / "texts" / "mastery93_text.txt").read_text().rstrip() + "\n"
scroll = (
    "# Journal 93 — Canonical Bernstein-Zelevinsky Filtration and Casselman's Comparison Conjecture — Kaidi Wu and Jun Yu\n\n"
    "Paper: Canonical Bernstein-Zelevinsky Filtration and Casselman's Comparison Conjecture — Kaidi Wu and Jun Yu\n"
    "arXiv: 2606.12288\n"
    "Absorbed: 2026-11-25\n\n"
    + entry_text
)
scrolls[coord] = scroll
out = C.implode(scrolls)
dest = P102 / "mastery-push" / "mastery.phext"
dest.parent.mkdir(exist_ok=True)
dest.write_bytes(out)
print("wrote", dest, len(out), "bytes")

# Verify by reparse.
back = {C.coord_tuple(c): t for c, t in parse(str(dest))}
assert len(back) == len(scrolls) == 94, len(back)
assert back[coord].rstrip() == scroll.rstrip()
print("verified: 94 scrolls; entry 93 scroll round-trips")
