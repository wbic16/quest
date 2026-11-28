"""Build the Paper 084 mastery artifacts:
1. mastery-source.pre084.json — the P083 pre-source (75 entries)
   plus entry 76 appended from p084/mastery76_text.txt.
2. mastery-push/mastery.phext — the P083 published mastery
   phext plus entry 77's scroll at 1.1.1/1.1.1/1.1.78, in the
   house's journal form. Entry 77's text is drawn from the
   LIVE Chapter 102 of the built tracker.
Verifies scroll count and the appended scroll's text after the
build. Mirrors build_mastery_p083.py."""
import json, sys
from pathlib import Path

sys.path.insert(0, str(Path.home() / "workspace" / "phext"))
sys.path.insert(0, str(Path.home() / "workspace" / "research-tracker" / "phextura"))
from parse_phext import parse  # noqa: E402
import convert as C  # noqa: E402

P84 = Path.home() / "workspace" / "thirst-quest" / "p084"
P85 = Path.home() / "workspace" / "thirst-quest" / "p085"

# 1. Pre-084 source: 75 entries + entry 76.
src = json.loads((P84 / "mastery-source.pre083.json").read_text())
assert len(src["entries"]) == 75, len(src["entries"])
src["entries"].append({
    "paper": "Equivariant extension of I_N-finite tempered distributions on real flag varieties",
    "arxiv": "arXiv:2611.27202v1",
    "date": "2026-11-25",
    "text": (P84 / "mastery76_text.txt").read_text(),
})
(P85 / "mastery-source.pre084.json").write_text(json.dumps(src, indent=1))
print("pre084 source entries:", len(src["entries"]))

# 2. Mastery phext: append entry 77's scroll.
scrolls = {C.coord_tuple(c): t for c, t in parse(str(P84 / "mastery-push" / "mastery.phext"))}
print("p083 mastery scrolls:", len(scrolls))
coord = (1, 1, 1, 1, 1, 1, 1, 1, 78)
assert coord not in scrolls
entry_text = (P85 / "mastery77_text.txt").read_text().rstrip() + "\n"
scroll = (
    "# Journal 77 — A proof of Casselman's comparison theorem — Ning Li, Gang Liu & Jun Yu\n\n"
    "Paper: A proof of Casselman's comparison theorem — Ning Li, Gang Liu & Jun Yu\n"
    "arXiv: arXiv:2102.03204v2 (revised 2021-08-25)\n"
    "Absorbed: 2026-11-25\n\n"
    + entry_text
)
scrolls[coord] = scroll
out = C.implode(scrolls)
dest = P85 / "mastery-push" / "mastery.phext"
dest.parent.mkdir(exist_ok=True)
dest.write_bytes(out)
print("wrote", dest, len(out), "bytes")

# Verify by reparse.
back = {C.coord_tuple(c): t for c, t in parse(str(dest))}
assert len(back) == len(scrolls) == 78, len(back)
assert back[coord].rstrip() == scroll.rstrip()
print("verified: 78 scrolls; entry 77 scroll round-trips")
