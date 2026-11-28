"""Build the Paper 082 mastery artifacts:
1. mastery-source.pre082.json — the P081 pre-source (73 entries)
   plus entry 74 appended from p082/mastery74_text.txt.
2. mastery-push/mastery.phext — the P081 published mastery
   phext plus entry 75's scroll at 1.1.1/1.1.1/1.1.76, in the
   house's journal form. Entry 75's text is drawn from the
   LIVE Chapter 100 of the built tracker.
Verifies scroll count and the appended scroll's text after the
build. Mirrors build_mastery_p081.py."""
import json, sys
from pathlib import Path

sys.path.insert(0, str(Path.home() / "workspace" / "phext"))
sys.path.insert(0, str(Path.home() / "workspace" / "research-tracker" / "phextura"))
from parse_phext import parse  # noqa: E402
import convert as C  # noqa: E402

P82 = Path.home() / "workspace" / "thirst-quest" / "p082"
P83 = Path.home() / "workspace" / "thirst-quest" / "p083"

# 1. Pre-082 source: 73 entries + entry 74.
src = json.loads((P82 / "mastery-source.pre081.json").read_text())
assert len(src["entries"]) == 73, len(src["entries"])
src["entries"].append({
    "paper": "Pasteur's Quadrant: Basic Science and Technological Innovation",
    "arxiv": "Brookings Institution Press, 1997 (ISBN 0815781776 paperback; 0815781784 hardcover)",
    "date": "2026-11-25",
    "text": (P82 / "mastery74_text.txt").read_text(),
})
(P83 / "mastery-source.pre082.json").write_text(json.dumps(src, indent=1))
print("pre082 source entries:", len(src["entries"]))

# 2. Mastery phext: append entry 75's scroll.
scrolls = {C.coord_tuple(c): t for c, t in parse(str(P82 / "mastery-push" / "mastery.phext"))}
print("p081 mastery scrolls:", len(scrolls))
coord = (1, 1, 1, 1, 1, 1, 1, 1, 76)
assert coord not in scrolls
entry_text = (P83 / "mastery75_text.txt").read_text().rstrip() + "\n"
scroll = (
    "# Journal 75 — Stability of the smooth Casselman-Jacquet functor — Kei Yuen Chan, Kaidi Wu, Jun Yu & Hongfeng Zhang\n\n"
    "Paper: Stability of the smooth Casselman-Jacquet functor — Kei Yuen Chan, Kaidi Wu, Jun Yu & Hongfeng Zhang\n"
    "arXiv: arXiv:2606.06243v2 (submitted 2026-06-04; revised 2026-08-06)\n"
    "Absorbed: 2026-11-25\n\n"
    + entry_text
)
scrolls[coord] = scroll
out = C.implode(scrolls)
dest = P83 / "mastery-push" / "mastery.phext"
dest.parent.mkdir(exist_ok=True)
dest.write_bytes(out)
print("wrote", dest, len(out), "bytes")

# Verify by reparse.
back = {C.coord_tuple(c): t for c, t in parse(str(dest))}
assert len(back) == len(scrolls) == 76, len(back)
assert back[coord].rstrip() == scroll.rstrip()
print("verified: 76 scrolls; entry 75 scroll round-trips")
