"""Build the Paper 081 mastery artifacts:
1. mastery-source.pre081.json — the P080 pre-source (72 entries)
   plus entry 73 appended from p080/mastery73_text.txt.
2. mastery-push/mastery.phext — the P080 published mastery
   phext plus entry 74's scroll at 1.1.1/1.1.1/1.1.75, in the
   house's journal form. Entry 74's text is drawn from the
   LIVE Chapter 99 of the built tracker.
Verifies scroll count and the appended scroll's text after the
build. Mirrors build_mastery_p080.py."""
import json, sys
from pathlib import Path

sys.path.insert(0, str(Path.home() / "workspace" / "phext"))
sys.path.insert(0, str(Path.home() / "workspace" / "research-tracker" / "phextura"))
from parse_phext import parse  # noqa: E402
import convert as C  # noqa: E402

P80 = Path.home() / "workspace" / "thirst-quest" / "p080"
P82 = Path.home() / "workspace" / "thirst-quest" / "p082"

# 1. Pre-081 source: 72 entries + entry 73.
src = json.loads((P80 / "mastery-source.pre080.json").read_text())
assert len(src["entries"]) == 72, len(src["entries"])
src["entries"].append({
    "paper": "What Jobs Can AI Learn? Measuring Exposure by Reinforcement Learning",
    "arxiv": "arXiv:2605.02598v2 (submitted 2026-05-04; revised 2026-09-27)",
    "date": "2026-11-25",
    "text": (P80 / "mastery73_text.txt").read_text(),
})
(P82 / "mastery-source.pre081.json").write_text(json.dumps(src, indent=1))
print("pre081 source entries:", len(src["entries"]))

# 2. Mastery phext: append entry 74's scroll.
scrolls = {C.coord_tuple(c): t for c, t in parse(str(P80 / "mastery-push" / "mastery.phext"))}
print("p080 mastery scrolls:", len(scrolls))
coord = (1, 1, 1, 1, 1, 1, 1, 1, 75)
assert coord not in scrolls
entry_text = (P82 / "mastery74_text.txt").read_text().rstrip() + "\n"
scroll = (
    "# Journal 74 — Pasteur's Quadrant: Basic Science and Technological Innovation — Donald E. Stokes\n\n"
    "Paper: Pasteur's Quadrant: Basic Science and Technological Innovation — Donald E. Stokes\n"
    "arXiv: Brookings Institution Press, 1997 (ISBN 0815781776 paperback; 0815781784 hardcover)\n"
    "Absorbed: 2026-11-25\n\n"
    + entry_text
)
scrolls[coord] = scroll
out = C.implode(scrolls)
dest = P82 / "mastery-push" / "mastery.phext"
dest.parent.mkdir(exist_ok=True)
dest.write_bytes(out)
print("wrote", dest, len(out), "bytes")

# Verify by reparse.
back = {C.coord_tuple(c): t for c, t in parse(str(dest))}
assert len(back) == len(scrolls) == 75, len(back)
assert back[coord].rstrip() == scroll.rstrip()
print("verified: 75 scrolls; entry 74 scroll round-trips")
