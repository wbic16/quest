"""Build the Paper 085 mastery artifacts:
1. mastery-source.pre085.json — the P084 pre-source (76 entries)
   plus entry 77 appended from p085/mastery77_text.txt.
2. mastery-push/mastery.phext — the P084 published mastery
   phext plus entry 78's scroll at 1.1.1/1.1.1/1.1.79, in the
   house's journal form. Entry 78's text is drawn from the
   LIVE Chapter 103 of the built tracker.
Verifies scroll count and the appended scroll's text after the
build. Mirrors build_mastery_p084.py."""
import json, sys
from pathlib import Path

sys.path.insert(0, str(Path.home() / "workspace" / "phext"))
sys.path.insert(0, str(Path.home() / "workspace" / "research-tracker" / "phextura"))
from parse_phext import parse  # noqa: E402
import convert as C  # noqa: E402

P85 = Path.home() / "workspace" / "thirst-quest" / "p085"
P86 = Path.home() / "workspace" / "thirst-quest" / "p086"

# 1. Pre-085 source: 76 entries + entry 77.
src = json.loads((P85 / "mastery-source.pre084.json").read_text())
assert len(src["entries"]) == 76, len(src["entries"])
src["entries"].append({
    "paper": "A proof of Casselman's comparison theorem",
    "arxiv": "arXiv:2102.03204v2",
    "date": "2026-11-25",
    "text": (P85 / "mastery77_text.txt").read_text(),
})
(P86 / "mastery-source.pre085.json").write_text(json.dumps(src, indent=1))
print("pre085 source entries:", len(src["entries"]))

# 2. Mastery phext: append entry 78's scroll.
scrolls = {C.coord_tuple(c): t for c, t in parse(str(P85 / "mastery-push" / "mastery.phext"))}
print("p084 mastery scrolls:", len(scrolls))
coord = (1, 1, 1, 1, 1, 1, 1, 1, 79)
assert coord not in scrolls
entry_text = (P86 / "mastery78_text.txt").read_text().rstrip() + "\n"
scroll = (
    "# Journal 78 — Schwartz homologies of representations of almost linear Nash groups — Yangyang Chen & Binyong Sun\n\n"
    "Paper: Schwartz homologies of representations of almost linear Nash groups — Yangyang Chen & Binyong Sun\n"
    "arXiv: arXiv:1901.00730v2 (revised 2026-09-11)\n"
    "Absorbed: 2026-11-25\n\n"
    + entry_text
)
scrolls[coord] = scroll
out = C.implode(scrolls)
dest = P86 / "mastery-push" / "mastery.phext"
dest.parent.mkdir(exist_ok=True)
dest.write_bytes(out)
print("wrote", dest, len(out), "bytes")

# Verify by reparse.
back = {C.coord_tuple(c): t for c, t in parse(str(dest))}
assert len(back) == len(scrolls) == 79, len(back)
assert back[coord].rstrip() == scroll.rstrip()
print("verified: 79 scrolls; entry 78 scroll round-trips")
