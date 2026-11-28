"""Build the Paper 079 mastery artifacts:
1. mastery-source.pre079.json — the P078 pre-source (70 entries)
   plus entry 71 appended from p078/mastery71_text.txt.
2. mastery-push/mastery.phext — the P078 published mastery
   phext plus entry 72's scroll at 1.1.1/1.1.1/1.1.73, in the
   house's journal form. Entry 72's text is drawn from the
   LIVE Chapter 97 of the built tracker.
Verifies scroll count and the appended scroll's text after the
build. Mirrors build_mastery_p078.py."""
import json, sys
from pathlib import Path

sys.path.insert(0, str(Path.home() / "workspace" / "phext"))
sys.path.insert(0, str(Path.home() / "workspace" / "research-tracker" / "phextura"))
from parse_phext import parse  # noqa: E402
import convert as C  # noqa: E402

P78 = Path.home() / "workspace" / "thirst-quest" / "p078"
P79 = Path.home() / "workspace" / "thirst-quest" / "p079"

# 1. Pre-079 source: 70 entries + entry 71.
src = json.loads((P78 / "mastery-source.pre078.json").read_text())
assert len(src["entries"]) == 70, len(src["entries"])
src["entries"].append({
    "paper": "Think you have Solved Question Answering? Try ARC, the AI2 Reasoning Challenge",
    "arxiv": "arXiv:1803.05457v1 (submitted 2018-03-14)",
    "date": "2026-11-25",
    "text": (P78 / "mastery71_text.txt").read_text(),
})
(P79 / "mastery-source.pre079.json").write_text(json.dumps(src, indent=1))
print("pre079 source entries:", len(src["entries"]))

# 2. Mastery phext: append entry 72's scroll.
scrolls = {C.coord_tuple(c): t for c, t in parse(str(P78 / "mastery-push" / "mastery.phext"))}
print("p078 mastery scrolls:", len(scrolls))
coord = (1, 1, 1, 1, 1, 1, 1, 1, 73)
assert coord not in scrolls
entry_text = (P79 / "mastery72_text.txt").read_text().rstrip() + "\n"
scroll = (
    "# Journal 72 — Parcae: Scaling Laws For Stable Looped Language Models — Prairie et al.\n\n"
    "Paper: Parcae: Scaling Laws For Stable Looped Language Models — Prairie et al.\n"
    "arXiv: arXiv:2604.12946v1 (submitted 2026-04-14)\n"
    "Absorbed: 2026-11-25\n\n"
    + entry_text
)
scrolls[coord] = scroll
out = C.implode(scrolls)
dest = P79 / "mastery-push" / "mastery.phext"
dest.parent.mkdir(exist_ok=True)
dest.write_bytes(out)
print("wrote", dest, len(out), "bytes")

# Verify by reparse.
back = {C.coord_tuple(c): t for c, t in parse(str(dest))}
assert len(back) == len(scrolls) == 73, len(back)
assert back[coord].rstrip() == scroll.rstrip()
print("verified: 73 scrolls; entry 72 scroll round-trips")
