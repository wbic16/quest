#!/usr/bin/env python3
"""Build the Paper 098 mastery artifacts:
1. mastery-source.pre098.json — the P097 pre-source (89 entries)
   plus entry 90 appended from p099/texts/mastery90_text.txt,
   giving 90 entries.
2. mastery-push/mastery.phext — the P097 published mastery
   phext plus entry 91's scroll at 1.1.1/1.1.1/1.1.92, in the
   house's journal form. Entry 91's text is drawn from the
   LIVE Chapter 116 of the built tracker.
Verifies scroll count and the appended scroll's text after the
build. Mirrors build_mastery_p097.py."""
import json, sys
from pathlib import Path

sys.path.insert(0, str(Path.home() / "workspace" / "phext"))
sys.path.insert(0, str(Path.home() / "workspace" / "research-tracker" / "phextura"))
from parse_phext import parse  # noqa: E402
import convert as C  # noqa: E402

P99 = Path.home() / "workspace" / "thirst-quest" / "p099"
P100 = Path.home() / "workspace" / "thirst-quest" / "p100"

# 1. Pre-098 source: 89 entries + entry 90.
src = json.loads((P99 / "mastery-source.pre097.json").read_text())
assert len(src["entries"]) == 89, len(src["entries"])
src["entries"].append({
    "paper": "Graded and Filtered Rings and Modules",
    "arxiv": "Lecture Notes in Mathematics 758, Springer, 1979 (the published book; no arXiv form)",
    "date": "2026-11-25",
    "text": (P99 / "texts" / "mastery90_text.txt").read_text(),
})
(P100 / "mastery-source.pre098.json").write_text(json.dumps(src, indent=1))
print("pre098 source entries:", len(src["entries"]))

# 2. Mastery phext: append entry 91's scroll.
scrolls = {C.coord_tuple(c): t for c, t in parse(str(P99 / "mastery-push" / "mastery.phext"))}
print("p097 mastery scrolls:", len(scrolls))
coord = (1, 1, 1, 1, 1, 1, 1, 1, 92)
assert coord not in scrolls
entry_text = (P100 / "texts" / "mastery91_text.txt").read_text().rstrip() + "\n"
scroll = (
    "# Journal 91 — The restriction of admissible representations to n — W. Casselman and M. S. Osborne\n\n"
    "Paper: The restriction of admissible representations to n — W. Casselman and M. S. Osborne\n"
    "arXiv: Mathematische Annalen 233 (1978), no. 3, 193-198 (the published paper; no arXiv form)\n"
    "Absorbed: 2026-11-25\n\n"
    + entry_text
)
scrolls[coord] = scroll
out = C.implode(scrolls)
dest = P100 / "mastery-push" / "mastery.phext"
dest.parent.mkdir(exist_ok=True)
dest.write_bytes(out)
print("wrote", dest, len(out), "bytes")

# Verify by reparse.
back = {C.coord_tuple(c): t for c, t in parse(str(dest))}
assert len(back) == len(scrolls) == 92, len(back)
assert back[coord].rstrip() == scroll.rstrip()
print("verified: 92 scrolls; entry 91 scroll round-trips")
