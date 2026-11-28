"""Build the Paper 083 mastery artifacts:
1. mastery-source.pre083.json — the P082 pre-source (74 entries)
   plus entry 75 appended from p083/mastery75_text.txt.
2. mastery-push/mastery.phext — the P082 published mastery
   phext plus entry 76's scroll at 1.1.1/1.1.1/1.1.77, in the
   house's journal form. Entry 76's text is drawn from the
   LIVE Chapter 101 of the built tracker.
Verifies scroll count and the appended scroll's text after the
build. Mirrors build_mastery_p082.py."""
import json, sys
from pathlib import Path

sys.path.insert(0, str(Path.home() / "workspace" / "phext"))
sys.path.insert(0, str(Path.home() / "workspace" / "research-tracker" / "phextura"))
from parse_phext import parse  # noqa: E402
import convert as C  # noqa: E402

P83 = Path.home() / "workspace" / "thirst-quest" / "p083"
P84 = Path.home() / "workspace" / "thirst-quest" / "p084"

# 1. Pre-083 source: 74 entries + entry 75.
src = json.loads((P83 / "mastery-source.pre082.json").read_text())
assert len(src["entries"]) == 74, len(src["entries"])
src["entries"].append({
    "paper": "Stability of the smooth Casselman-Jacquet functor",
    "arxiv": "arXiv:2606.06243v2",
    "date": "2026-11-25",
    "text": (P83 / "mastery75_text.txt").read_text(),
})
(P84 / "mastery-source.pre083.json").write_text(json.dumps(src, indent=1))
print("pre083 source entries:", len(src["entries"]))

# 2. Mastery phext: append entry 76's scroll.
scrolls = {C.coord_tuple(c): t for c, t in parse(str(P83 / "mastery-push" / "mastery.phext"))}
print("p082 mastery scrolls:", len(scrolls))
coord = (1, 1, 1, 1, 1, 1, 1, 1, 77)
assert coord not in scrolls
entry_text = (P84 / "mastery76_text.txt").read_text().rstrip() + "\n"
scroll = (
    "# Journal 76 — Equivariant extension of I_N-finite tempered distributions on real flag varieties — Junyan Xiao\n\n"
    "Paper: Equivariant extension of I_N-finite tempered distributions on real flag varieties — Junyan Xiao\n"
    "arXiv: arXiv:2611.27202v1 (submitted 2026-11-20)\n"
    "Absorbed: 2026-11-25\n\n"
    + entry_text
)
scrolls[coord] = scroll
out = C.implode(scrolls)
dest = P84 / "mastery-push" / "mastery.phext"
dest.parent.mkdir(exist_ok=True)
dest.write_bytes(out)
print("wrote", dest, len(out), "bytes")

# Verify by reparse.
back = {C.coord_tuple(c): t for c, t in parse(str(dest))}
assert len(back) == len(scrolls) == 77, len(back)
assert back[coord].rstrip() == scroll.rstrip()
print("verified: 77 scrolls; entry 76 scroll round-trips")
