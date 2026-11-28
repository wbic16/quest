"""Build the Paper 077 mastery artifacts:
1. mastery-source.pre077.json — the P076 pre-source (68 entries)
   plus entry 69 appended from p076/mastery69_text.txt.
2. mastery-push/mastery.phext — the P076 published mastery
   phext plus entry 70's scroll at 1.1.1/1.1.1/1.1.71, in the
   house's journal form. Entry 70's text is drawn from the
   LIVE Chapter 95 of the built tracker.
Verifies scroll count and the appended scroll's text after the
build. Mirrors build_mastery_p076.py."""
import json, sys
from pathlib import Path

sys.path.insert(0, str(Path.home() / "workspace" / "phext"))
sys.path.insert(0, str(Path.home() / "workspace" / "research-tracker" / "phextura"))
from parse_phext import parse  # noqa: E402
import convert as C  # noqa: E402

P76 = Path.home() / "workspace" / "thirst-quest" / "p076"
P77 = Path.home() / "workspace" / "thirst-quest" / "p077"

# 1. Pre-077 source: 68 entries + entry 69.
src = json.loads((P76 / "mastery-source.pre076.json").read_text())
assert len(src["entries"]) == 68, len(src["entries"])
src["entries"].append({
    "paper": "Universal Transformers",
    "arxiv": "arXiv:1807.03819v3 (submitted 2018-07-10)",
    "date": "2026-11-25",
    "text": (P76 / "mastery69_text.txt").read_text(),
})
(P77 / "mastery-source.pre077.json").write_text(json.dumps(src, indent=1))
print("pre077 source entries:", len(src["entries"]))

# 2. Mastery phext: append entry 70's scroll.
scrolls = {C.coord_tuple(c): t for c, t in parse(str(P76 / "mastery-push" / "mastery.phext"))}
print("p076 mastery scrolls:", len(scrolls))
coord = (1, 1, 1, 1, 1, 1, 1, 1, 71)
assert coord not in scrolls
entry_text = (P77 / "mastery70_text.txt").read_text().rstrip() + "\n"
scroll = (
    "# Journal 70 — HellaSwag: Can a Machine Really Finish Your Sentence? — Zellers et al.\n\n"
    "Paper: HellaSwag: Can a Machine Really Finish Your Sentence? — Zellers et al.\n"
    "arXiv: arXiv:1905.07830v1 (submitted 2019-05-19)\n"
    "Absorbed: 2026-11-25\n\n"
    + entry_text
)
scrolls[coord] = scroll
out = C.implode(scrolls)
dest = P77 / "mastery-push" / "mastery.phext"
dest.parent.mkdir(exist_ok=True)
dest.write_bytes(out)
print("wrote", dest, len(out), "bytes")

# Verify by reparse.
back = {C.coord_tuple(c): t for c, t in parse(str(dest))}
assert len(back) == len(scrolls) == 71, len(back)
assert back[coord].rstrip() == scroll.rstrip()
print("verified: 71 scrolls; entry 70 scroll round-trips")
