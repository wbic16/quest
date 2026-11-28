#!/usr/bin/env python3
"""Build the Paper 090 mastery artifacts:
1. mastery-source.pre090.json — the P089 pre-source (81 entries)
   plus entry 82 appended from p091/texts/mastery82_text.txt.
2. mastery-push/mastery.phext — the P089 published mastery
   phext plus entry 83's scroll at 1.1.1/1.1.1/1.1.84, in the
   house's journal form. Entry 83's text is drawn from the
   LIVE Chapter 108 of the built tracker.
Verifies scroll count and the appended scroll's text after the
build. Mirrors build_mastery_p089.py."""
import json, sys
from pathlib import Path

sys.path.insert(0, str(Path.home() / "workspace" / "phext"))
sys.path.insert(0, str(Path.home() / "workspace" / "research-tracker" / "phextura"))
from parse_phext import parse  # noqa: E402
import convert as C  # noqa: E402

P91 = Path.home() / "workspace" / "thirst-quest" / "p091"
P92 = Path.home() / "workspace" / "thirst-quest" / "p092"

# 1. Pre-090 source: 81 entries + entry 82.
src = json.loads((P91 / "mastery-source.pre089.json").read_text())
assert len(src["entries"]) == 81, len(src["entries"])
src["entries"].append({
    "paper": "Bruhat filtrations and Whittaker vectors for real groups",
    "arxiv": "Proc. Sympos. Pure Math. 68, Amer. Math. Soc., 2000, pp. 151-190 (the published version; no arXiv form)",
    "date": "2026-11-25",
    "text": (P91 / "texts" / "mastery82_text.txt").read_text(),
})
(P92 / "mastery-source.pre090.json").write_text(json.dumps(src, indent=1))
print("pre090 source entries:", len(src["entries"]))

# 2. Mastery phext: append entry 83's scroll.
scrolls = {C.coord_tuple(c): t for c, t in parse(str(P91 / "mastery-push" / "mastery.phext"))}
print("p089 mastery scrolls:", len(scrolls))
coord = (1, 1, 1, 1, 1, 1, 1, 1, 84)
assert coord not in scrolls
entry_text = (P92 / "texts" / "mastery83_text.txt").read_text().rstrip() + "\n"
scroll = (
    "# Journal 83 — A remark on Casselman's comparison theorem — Henryk Hecht and Joseph L. Taylor\n\n"
    "Paper: A remark on Casselman's comparison theorem — Henryk Hecht and Joseph L. Taylor\n"
    "arXiv: Progr. Math. 158, Birkhauser, 1998, pp. 139-146 (the published proceedings chapter; no arXiv form)\n"
    "Absorbed: 2026-11-25\n\n"
    + entry_text
)
scrolls[coord] = scroll
out = C.implode(scrolls)
dest = P92 / "mastery-push" / "mastery.phext"
dest.parent.mkdir(exist_ok=True)
dest.write_bytes(out)
print("wrote", dest, len(out), "bytes")

# Verify by reparse.
back = {C.coord_tuple(c): t for c, t in parse(str(dest))}
assert len(back) == len(scrolls) == 84, len(back)
assert back[coord].rstrip() == scroll.rstrip()
print("verified: 84 scrolls; entry 83 scroll round-trips")
