"""Build the Paper 086 mastery artifacts:
1. mastery-source.pre086.json — the P085 pre-source (77 entries)
   plus entry 78 appended from p086/mastery78_text.txt.
2. mastery-push/mastery.phext — the P085 published mastery
   phext plus entry 79's scroll at 1.1.1/1.1.1/1.1.80, in the
   house's journal form. Entry 79's text is drawn from the
   LIVE Chapter 104 of the built tracker.
Verifies scroll count and the appended scroll's text after the
build. Mirrors build_mastery_p085.py."""
import json, sys
from pathlib import Path

sys.path.insert(0, str(Path.home() / "workspace" / "phext"))
sys.path.insert(0, str(Path.home() / "workspace" / "research-tracker" / "phextura"))
from parse_phext import parse  # noqa: E402
import convert as C  # noqa: E402

P86 = Path.home() / "workspace" / "thirst-quest" / "p086"
P88 = Path.home() / "workspace" / "thirst-quest" / "p088"

# 1. Pre-086 source: 77 entries + entry 78.
src = json.loads((P86 / "mastery-source.pre085.json").read_text())
assert len(src["entries"]) == 77, len(src["entries"])
src["entries"].append({
    "paper": "Schwartz homologies of representations of almost linear Nash groups",
    "arxiv": "arXiv:1901.00730v2",
    "date": "2026-11-25",
    "text": (P86 / "mastery78_text.txt").read_text(),
})
(P88 / "mastery-source.pre086.json").write_text(json.dumps(src, indent=1))
print("pre086 source entries:", len(src["entries"]))

# 2. Mastery phext: append entry 79's scroll.
scrolls = {C.coord_tuple(c): t for c, t in parse(str(P86 / "mastery-push" / "mastery.phext"))}
print("p085 mastery scrolls:", len(scrolls))
coord = (1, 1, 1, 1, 1, 1, 1, 1, 80)
assert coord not in scrolls
entry_text = (P88 / "mastery79_text.txt").read_text().rstrip() + "\n"
scroll = (
    "# Journal 79 — Generalized Jacquet modules of parabolically induced representations — Noriyuki Abe\n\n"
    "Paper: Generalized Jacquet modules of parabolically induced representations — Noriyuki Abe\n"
    "arXiv: Publ. Res. Inst. Math. Sci. 48 (2012), 419-473 (DOI 10.2977/PRIMS/75)\n"
    "Absorbed: 2026-11-25\n\n"
    + entry_text
)
scrolls[coord] = scroll
out = C.implode(scrolls)
dest = P88 / "mastery-push" / "mastery.phext"
dest.parent.mkdir(exist_ok=True)
dest.write_bytes(out)
print("wrote", dest, len(out), "bytes")

# Verify by reparse.
back = {C.coord_tuple(c): t for c, t in parse(str(dest))}
assert len(back) == len(scrolls) == 80, len(back)
assert back[coord].rstrip() == scroll.rstrip()
print("verified: 80 scrolls; entry 79 scroll round-trips")
