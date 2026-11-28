#!/usr/bin/env python3
"""Build the Paper 097 mastery artifacts:
1. mastery-source.pre097.json — the P096 pre-source (88 entries)
   plus entry 89 appended from p098/texts/mastery89_text.txt,
   giving 89 entries.
2. mastery-push/mastery.phext — the P096 published mastery
   phext plus entry 90's scroll at 1.1.1/1.1.1/1.1.91, in the
   house's journal form. Entry 90's text is drawn from the
   LIVE Chapter 115 of the built tracker.
Verifies scroll count and the appended scroll's text after the
build. Mirrors build_mastery_p096.py."""
import json, sys
from pathlib import Path

sys.path.insert(0, str(Path.home() / "workspace" / "phext"))
sys.path.insert(0, str(Path.home() / "workspace" / "research-tracker" / "phextura"))
from parse_phext import parse  # noqa: E402
import convert as C  # noqa: E402

P98 = Path.home() / "workspace" / "thirst-quest" / "p098"
P99 = Path.home() / "workspace" / "thirst-quest" / "p099"

# 1. Pre-097 source: 88 entries + entry 89.
src = json.loads((P98 / "mastery-source.pre096.json").read_text())
assert len(src["entries"]) == 88, len(src["entries"])
src["entries"].append({
    "paper": "The restriction of admissible modules to parabolic subalgebras",
    "arxiv": "Transactions of the American Mathematical Society 272 (1982), no. 1, 333-350 (the published paper; no arXiv form)",
    "date": "2026-11-25",
    "text": (P98 / "texts" / "mastery89_text.txt").read_text(),
})
(P99 / "mastery-source.pre097.json").write_text(json.dumps(src, indent=1))
print("pre097 source entries:", len(src["entries"]))

# 2. Mastery phext: append entry 90's scroll.
scrolls = {C.coord_tuple(c): t for c, t in parse(str(P98 / "mastery-push" / "mastery.phext"))}
print("p096 mastery scrolls:", len(scrolls))
coord = (1, 1, 1, 1, 1, 1, 1, 1, 91)
assert coord not in scrolls
entry_text = (P99 / "texts" / "mastery90_text.txt").read_text().rstrip() + "\n"
scroll = (
    "# Journal 90 — Graded and Filtered Rings and Modules — C. Nastasescu and F. Van Oystaeyen\n\n"
    "Paper: Graded and Filtered Rings and Modules — C. Nastasescu and F. Van Oystaeyen\n"
    "arXiv: Lecture Notes in Mathematics 758, Springer, 1979 (the published book; no arXiv form)\n"
    "Absorbed: 2026-11-25\n\n"
    + entry_text
)
scrolls[coord] = scroll
out = C.implode(scrolls)
dest = P99 / "mastery-push" / "mastery.phext"
dest.parent.mkdir(exist_ok=True)
dest.write_bytes(out)
print("wrote", dest, len(out), "bytes")

# Verify by reparse.
back = {C.coord_tuple(c): t for c, t in parse(str(dest))}
assert len(back) == len(scrolls) == 91, len(back)
assert back[coord].rstrip() == scroll.rstrip()
print("verified: 91 scrolls; entry 90 scroll round-trips")
