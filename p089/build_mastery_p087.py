"""Build the Paper 087 mastery artifacts:
1. mastery-source.pre087.json — the P086 pre-source (78 entries)
   plus entry 79 appended from p088/mastery79_text.txt.
2. mastery-push/mastery.phext — the P086 published mastery
   phext plus entry 80's scroll at 1.1.1/1.1.1/1.1.81, in the
   house's journal form. Entry 80's text is drawn from the
   LIVE Chapter 105 of the built tracker.
Verifies scroll count and the appended scroll's text after the
build. Mirrors build_mastery_p086.py."""
import json, sys
from pathlib import Path

sys.path.insert(0, str(Path.home() / "workspace" / "phext"))
sys.path.insert(0, str(Path.home() / "workspace" / "research-tracker" / "phextura"))
from parse_phext import parse  # noqa: E402
import convert as C  # noqa: E402

P88 = Path.home() / "workspace" / "thirst-quest" / "p088"
P89 = Path.home() / "workspace" / "thirst-quest" / "p089"

# 1. Pre-087 source: 78 entries + entry 79.
src = json.loads((P88 / "mastery-source.pre086.json").read_text())
assert len(src["entries"]) == 78, len(src["entries"])
src["entries"].append({
    "paper": "Generalized Jacquet modules of parabolically induced representations",
    "arxiv": "Publ. Res. Inst. Math. Sci. 48 (2012), 419-473 (DOI 10.2977/PRIMS/75)",
    "date": "2026-11-25",
    "text": (P88 / "mastery79_text.txt").read_text(),
})
(P89 / "mastery-source.pre087.json").write_text(json.dumps(src, indent=1))
print("pre087 source entries:", len(src["entries"]))

# 2. Mastery phext: append entry 80's scroll.
scrolls = {C.coord_tuple(c): t for c, t in parse(str(P88 / "mastery-push" / "mastery.phext"))}
print("p086 mastery scrolls:", len(scrolls))
coord = (1, 1, 1, 1, 1, 1, 1, 1, 81)
assert coord not in scrolls
entry_text = (P89 / "texts" / "mastery80_text.txt").read_text().rstrip() + "\n"
scroll = (
    "# Journal 80 — Schwartz functions on Nash manifolds — Avraham Aizenbud and Dmitry Gourevitch\n\n"
    "Paper: Schwartz functions on Nash manifolds — Avraham Aizenbud and Dmitry Gourevitch\n"
    "arXiv: arXiv:0704.2891v3 [math.AG] 5 Dec 2007 (journal form: Int. Math. Res. Not. IMRN 2008, no. 5, Art. ID rnm155, 37 pp.)\n"
    "Absorbed: 2026-11-25\n\n"
    + entry_text
)
scrolls[coord] = scroll
out = C.implode(scrolls)
dest = P89 / "mastery-push" / "mastery.phext"
dest.parent.mkdir(exist_ok=True)
dest.write_bytes(out)
print("wrote", dest, len(out), "bytes")

# Verify by reparse.
back = {C.coord_tuple(c): t for c, t in parse(str(dest))}
assert len(back) == len(scrolls) == 81, len(back)
assert back[coord].rstrip() == scroll.rstrip()
print("verified: 81 scrolls; entry 80 scroll round-trips")
