"""Build the Paper 078 mastery artifacts:
1. mastery-source.pre078.json — the P077 pre-source (69 entries)
   plus entry 70 appended from p077/mastery70_text.txt.
2. mastery-push/mastery.phext — the P077 published mastery
   phext plus entry 71's scroll at 1.1.1/1.1.1/1.1.72, in the
   house's journal form. Entry 71's text is drawn from the
   LIVE Chapter 96 of the built tracker.
Verifies scroll count and the appended scroll's text after the
build. Mirrors build_mastery_p077.py."""
import json, sys
from pathlib import Path

sys.path.insert(0, str(Path.home() / "workspace" / "phext"))
sys.path.insert(0, str(Path.home() / "workspace" / "research-tracker" / "phextura"))
from parse_phext import parse  # noqa: E402
import convert as C  # noqa: E402

P77 = Path.home() / "workspace" / "thirst-quest" / "p077"
P78 = Path.home() / "workspace" / "thirst-quest" / "p078"

# 1. Pre-078 source: 69 entries + entry 70.
src = json.loads((P77 / "mastery-source.pre077.json").read_text())
assert len(src["entries"]) == 69, len(src["entries"])
src["entries"].append({
    "paper": "HellaSwag: Can a Machine Really Finish Your Sentence?",
    "arxiv": "arXiv:1905.07830v1 (submitted 2019-05-19)",
    "date": "2026-11-25",
    "text": (P77 / "mastery70_text.txt").read_text(),
})
(P78 / "mastery-source.pre078.json").write_text(json.dumps(src, indent=1))
print("pre078 source entries:", len(src["entries"]))

# 2. Mastery phext: append entry 71's scroll.
scrolls = {C.coord_tuple(c): t for c, t in parse(str(P77 / "mastery-push" / "mastery.phext"))}
print("p077 mastery scrolls:", len(scrolls))
coord = (1, 1, 1, 1, 1, 1, 1, 1, 72)
assert coord not in scrolls
entry_text = (P78 / "mastery71_text.txt").read_text().rstrip() + "\n"
scroll = (
    "# Journal 71 — Think you have Solved Question Answering? Try ARC, the AI2 Reasoning Challenge — Clark et al.\n\n"
    "Paper: Think you have Solved Question Answering? Try ARC, the AI2 Reasoning Challenge — Clark et al.\n"
    "arXiv: arXiv:1803.05457v1 (submitted 2018-03-14)\n"
    "Absorbed: 2026-11-25\n\n"
    + entry_text
)
scrolls[coord] = scroll
out = C.implode(scrolls)
dest = P78 / "mastery-push" / "mastery.phext"
dest.parent.mkdir(exist_ok=True)
dest.write_bytes(out)
print("wrote", dest, len(out), "bytes")

# Verify by reparse.
back = {C.coord_tuple(c): t for c, t in parse(str(dest))}
assert len(back) == len(scrolls) == 72, len(back)
assert back[coord].rstrip() == scroll.rstrip()
print("verified: 72 scrolls; entry 71 scroll round-trips")
