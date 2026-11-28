"""Build the Paper 076 mastery artifacts (recovery pass):
1. mastery-source.pre076.json — the P075 pre-source (67 entries)
   plus entry 68 appended from p075/mastery68_text.txt.
2. mastery-push/mastery.phext — the P075 published mastery
   phext plus entry 69's scroll at 1.1.1/1.1.1/1.1.70, in the
   house's journal form. Entry 69's text is drawn from the
   LIVE Chapter 94 of the built tracker (the audited
   integration), not from the stopped pass's drafts.
Verifies scroll count and the appended scroll's text after the
build. Mirrors the P075 pass's machinery."""
import json, sys
from pathlib import Path

sys.path.insert(0, str(Path.home() / "workspace" / "phext"))
sys.path.insert(0, str(Path.home() / "workspace" / "research-tracker" / "phextura"))
from parse_phext import parse  # noqa: E402
import convert as C  # noqa: E402

P75 = Path.home() / "workspace" / "thirst-quest" / "p075"
P76 = Path.home() / "workspace" / "thirst-quest" / "p076"

# 1. Pre-076 source: 67 entries + entry 68.
src = json.loads((P75 / "mastery-source.pre075.json").read_text())
assert len(src["entries"]) == 67, len(src["entries"])
src["entries"].append({
    "paper": "WinoGrande: An Adversarial Winograd Schema Challenge at Scale",
    "arxiv": "arXiv:1907.10641v2 (submitted 2019-07-24)",
    "date": "2026-11-25",
    "text": (P75 / "mastery68_text.txt").read_text(),
})
(P76 / "mastery-source.pre076.json").write_text(json.dumps(src, indent=1))
print("pre076 source entries:", len(src["entries"]))

# 2. Mastery phext: append entry 69's scroll.
scrolls = {C.coord_tuple(c): t for c, t in parse(str(P75 / "mastery-push" / "mastery.phext"))}
print("p075 mastery scrolls:", len(scrolls))
coord = (1, 1, 1, 1, 1, 1, 1, 1, 70)
assert coord not in scrolls
entry_text = (P76 / "mastery69_text.txt").read_text().rstrip() + "\n"
scroll = (
    "# Journal 69 — Universal Transformers — Dehghani et al.\n\n"
    "Paper: Universal Transformers — Dehghani et al.\n"
    "arXiv: arXiv:1807.03819v3 (submitted 2018-07-10)\n"
    "Absorbed: 2026-11-25\n\n"
    + entry_text
)
scrolls[coord] = scroll
out = C.implode(scrolls)
dest = P76 / "mastery-push" / "mastery.phext"
dest.parent.mkdir(exist_ok=True)
dest.write_bytes(out)
print("wrote", dest, len(out), "bytes")

# Verify by reparse.
back = {C.coord_tuple(c): t for c, t in parse(str(dest))}
assert len(back) == len(scrolls) == 70, len(back)
assert back[coord].rstrip() == scroll.rstrip()
print("verified: 70 scrolls; entry 69 scroll round-trips")
