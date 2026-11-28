"""Build the Paper 080 mastery artifacts:
1. mastery-source.pre080.json — the P079 pre-source (71 entries)
   plus entry 72 appended from p079/mastery72_text.txt.
2. mastery-push/mastery.phext — the P079 published mastery
   phext plus entry 73's scroll at 1.1.1/1.1.1/1.1.74, in the
   house's journal form. Entry 73's text is drawn from the
   LIVE Chapter 98 of the built tracker.
Verifies scroll count and the appended scroll's text after the
build. Mirrors build_mastery_p079.py."""
import json, sys
from pathlib import Path

sys.path.insert(0, str(Path.home() / "workspace" / "phext"))
sys.path.insert(0, str(Path.home() / "workspace" / "research-tracker" / "phextura"))
from parse_phext import parse  # noqa: E402
import convert as C  # noqa: E402

P79 = Path.home() / "workspace" / "thirst-quest" / "p079"
P80 = Path.home() / "workspace" / "thirst-quest" / "p080"

# 1. Pre-080 source: 71 entries + entry 72.
src = json.loads((P79 / "mastery-source.pre079.json").read_text())
assert len(src["entries"]) == 71, len(src["entries"])
src["entries"].append({
    "paper": "Parcae: Scaling Laws For Stable Looped Language Models",
    "arxiv": "arXiv:2604.12946v1 (submitted 2026-04-14)",
    "date": "2026-11-25",
    "text": (P79 / "mastery72_text.txt").read_text(),
})
(P80 / "mastery-source.pre080.json").write_text(json.dumps(src, indent=1))
print("pre080 source entries:", len(src["entries"]))

# 2. Mastery phext: append entry 73's scroll.
scrolls = {C.coord_tuple(c): t for c, t in parse(str(P79 / "mastery-push" / "mastery.phext"))}
print("p079 mastery scrolls:", len(scrolls))
coord = (1, 1, 1, 1, 1, 1, 1, 1, 74)
assert coord not in scrolls
entry_text = (P80 / "mastery73_text.txt").read_text().rstrip() + "\n"
scroll = (
    "# Journal 73 — What Jobs Can AI Learn? Measuring Exposure by Reinforcement Learning — Moreira Tomei & Klein Teeselink\n\n"
    "Paper: What Jobs Can AI Learn? Measuring Exposure by Reinforcement Learning — Moreira Tomei & Klein Teeselink\n"
    "arXiv: arXiv:2605.02598v2 (submitted 2026-05-04; revised 2026-09-27)\n"
    "Absorbed: 2026-11-25\n\n"
    + entry_text
)
scrolls[coord] = scroll
out = C.implode(scrolls)
dest = P80 / "mastery-push" / "mastery.phext"
dest.parent.mkdir(exist_ok=True)
dest.write_bytes(out)
print("wrote", dest, len(out), "bytes")

# Verify by reparse.
back = {C.coord_tuple(c): t for c, t in parse(str(dest))}
assert len(back) == len(scrolls) == 74, len(back)
assert back[coord].rstrip() == scroll.rstrip()
print("verified: 74 scrolls; entry 73 scroll round-trips")
