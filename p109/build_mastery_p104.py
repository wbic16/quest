#!/usr/bin/env python3
"""Build the Paper 104 mastery artifacts:
1. mastery-source.pre104.json — the P103 pre-source (95 entries)
   plus entry 96 appended from p108/texts/mastery96_text.txt,
   giving 96 entries.
2. mastery-push/mastery.phext — the P103 published mastery
   phext plus entry 97's scroll at 1.1.1/1.1.1/1.1.98, in the
   house's journal form.
Verifies scroll count and the appended scroll's text after the
build. Mirrors build_mastery_p103.py."""
import json, sys
from pathlib import Path

sys.path.insert(0, str(Path.home() / "workspace" / "phext"))
sys.path.insert(0, str(Path.home() / "workspace" / "research-tracker" / "phextura"))
from parse_phext import parse  # noqa: E402
import convert as C  # noqa: E402

P108 = Path.home() / "workspace" / "thirst-quest" / "p108"
P109 = Path.home() / "workspace" / "thirst-quest" / "p109"

# 1. Pre-104 source: 95 entries + entry 96.
src = json.loads((P108 / "mastery-source.pre103.json").read_text())
assert len(src["entries"]) == 95, len(src["entries"])
src["entries"].append({
    "paper": "Breaking the Square-Root Barrier for the Log-Rank Conjecture",
    "arxiv": "cogentic_research_papers/logrank_conjecture (google-research), commit 4a7bc8ab0bc7",
    "date": "2026-11-25",
    "text": (P108 / "texts" / "mastery96_text.txt").read_text(),
})
(P109 / "mastery-source.pre104.json").write_text(json.dumps(src, indent=1))
print("pre104 source entries:", len(src["entries"]))

# 2. Mastery phext: append entry 97's scroll.
scrolls = {C.coord_tuple(c): t for c, t in parse(str(P108 / "mastery-push" / "mastery.phext"))}
print("p103 mastery scrolls:", len(scrolls))
coord = (1, 1, 1, 1, 1, 1, 1, 1, 98)
assert coord not in scrolls
entry_text = (P109 / "texts" / "mastery97_text.txt").read_text().rstrip() + "\n"
scroll = (
    "# Journal 97 — An algebraic quantization of gravity from the null cone — Chandrasekaran\n\n"
    "Paper: An algebraic quantization of gravity from the null cone — Venkatesa Chandrasekaran\n"
    "Source: arXiv:2611.34924v1 [hep-th] (cross-listed gr-qc, math-ph)\n"
    "Absorbed: 2026-11-26\n\n"
    + entry_text
)
scrolls[coord] = scroll
out = C.implode(scrolls)
dest = P109 / "mastery-push" / "mastery.phext"
dest.parent.mkdir(exist_ok=True)
dest.write_bytes(out)
print("wrote", dest, len(out), "bytes")

# Verify by reparse.
back = {C.coord_tuple(c): t for c, t in parse(str(dest))}
assert len(back) == len(scrolls) == 98, len(back)
assert back[coord].rstrip() == scroll.rstrip()
print("verified: 98 scrolls; entry 97 scroll round-trips")
