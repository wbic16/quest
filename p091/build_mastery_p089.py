#!/usr/bin/env python3
"""Build the Paper 089 mastery artifacts:
1. mastery-source.pre089.json — the P088 pre-source (81 entries)
   plus entry 81 appended from p090/texts/mastery81_text.txt.
2. mastery-push/mastery.phext — the P088 published mastery
   phext plus entry 82's scroll at 1.1.1/1.1.1/1.1.83, in the
   house's journal form. Entry 82's text is drawn from the
   LIVE Chapter 107 of the built tracker.
Verifies scroll count and the appended scroll's text after the
build. Mirrors build_mastery_p088.py."""
import json, sys
from pathlib import Path

sys.path.insert(0, str(Path.home() / "workspace" / "phext"))
sys.path.insert(0, str(Path.home() / "workspace" / "research-tracker" / "phextura"))
from parse_phext import parse  # noqa: E402
import convert as C  # noqa: E402

P90 = Path.home() / "workspace" / "thirst-quest" / "p090"
P91 = Path.home() / "workspace" / "thirst-quest" / "p091"

# 1. Pre-089 source: 80 entries + entry 81.
src = json.loads((P90 / "mastery-source.pre088.json").read_text())
assert len(src["entries"]) == 80, len(src["entries"])
src["entries"].append({
    "paper": "Unitary representations and complex analysis",
    "arxiv": "Lecture Notes in Math. 1931, Springer, 2008, pp. 259-344 (author's final version of 2 January 2008)",
    "date": "2026-11-25",
    "text": (P90 / "texts" / "mastery81_text.txt").read_text(),
})
(P91 / "mastery-source.pre089.json").write_text(json.dumps(src, indent=1))
print("pre089 source entries:", len(src["entries"]))

# 2. Mastery phext: append entry 82's scroll.
scrolls = {C.coord_tuple(c): t for c, t in parse(str(P90 / "mastery-push" / "mastery.phext"))}
print("p088 mastery scrolls:", len(scrolls))
coord = (1, 1, 1, 1, 1, 1, 1, 1, 83)
assert coord not in scrolls
entry_text = (P91 / "texts" / "mastery82_text.txt").read_text().rstrip() + "\n"
scroll = (
    "# Journal 82 — Bruhat filtrations and Whittaker vectors for real groups — William Casselman, Henryk Hecht, and Dragan Miličić\n\n"
    "Paper: Bruhat filtrations and Whittaker vectors for real groups — William Casselman, Henryk Hecht, and Dragan Miličić\n"
    "arXiv: Proc. Sympos. Pure Math. 68, Amer. Math. Soc., 2000, pp. 151-190 (the published version; no arXiv form)\n"
    "Absorbed: 2026-11-25\n\n"
    + entry_text
)
scrolls[coord] = scroll
out = C.implode(scrolls)
dest = P91 / "mastery-push" / "mastery.phext"
dest.parent.mkdir(exist_ok=True)
dest.write_bytes(out)
print("wrote", dest, len(out), "bytes")

# Verify by reparse.
back = {C.coord_tuple(c): t for c, t in parse(str(dest))}
assert len(back) == len(scrolls) == 83, len(back)
assert back[coord].rstrip() == scroll.rstrip()
print("verified: 83 scrolls; entry 82 scroll round-trips")
