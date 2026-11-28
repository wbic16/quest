#!/usr/bin/env python3
"""Build the Paper 103 mastery artifacts:
1. mastery-source.pre103.json — the P102 pre-source (94 entries)
   plus entry 95 appended from p107/texts/mastery95_text.txt,
   giving 95 entries.
2. mastery-push/mastery.phext — the P102 published mastery
   phext plus entry 96's scroll at 1.1.1/1.1.1/1.1.97, in the
   house's journal form.
Verifies scroll count and the appended scroll's text after the
build. Mirrors build_mastery_p102.py."""
import json, sys
from pathlib import Path

sys.path.insert(0, str(Path.home() / "workspace" / "phext"))
sys.path.insert(0, str(Path.home() / "workspace" / "research-tracker" / "phextura"))
from parse_phext import parse  # noqa: E402
import convert as C  # noqa: E402

P107 = Path.home() / "workspace" / "thirst-quest" / "p107"
P108 = Path.home() / "workspace" / "thirst-quest" / "p108"

# 1. Pre-103 source: 94 entries + entry 95.
src = json.loads((P107 / "mastery-source.pre102.json").read_text())
assert len(src["entries"]) == 94, len(src["entries"])
src["entries"].append({
    "paper": "Continuous Latent Diffusion Language Model",
    "arxiv": "2605.06548",
    "date": "2026-11-25",
    "text": (P107 / "texts" / "mastery95_text.txt").read_text(),
})
(P108 / "mastery-source.pre103.json").write_text(json.dumps(src, indent=1))
print("pre103 source entries:", len(src["entries"]))

# 2. Mastery phext: append entry 96's scroll.
scrolls = {C.coord_tuple(c): t for c, t in parse(str(P107 / "mastery-push" / "mastery.phext"))}
print("p102 mastery scrolls:", len(scrolls))
coord = (1, 1, 1, 1, 1, 1, 1, 1, 97)
assert coord not in scrolls
entry_text = (P108 / "texts" / "mastery96_text.txt").read_text().rstrip() + "\n"
scroll = (
    "# Journal 96 — Breaking the Square-Root Barrier for the Log-Rank Conjecture — Cogentic\n\n"
    "Paper: Breaking the Square-Root Barrier for the Log-Rank Conjecture — Cogentic (no human byline; entirely obtained by Cogentic using Gemini 4 as the base model)\n"
    "Source: cogentic_research_papers/logrank_conjecture (google-research/google-research), tree at commit 4a7bc8ab0bc7\n"
    "Absorbed: 2026-11-25\n\n"
    + entry_text
)
scrolls[coord] = scroll
out = C.implode(scrolls)
dest = P108 / "mastery-push" / "mastery.phext"
dest.parent.mkdir(exist_ok=True)
dest.write_bytes(out)
print("wrote", dest, len(out), "bytes")

# Verify by reparse.
back = {C.coord_tuple(c): t for c, t in parse(str(dest))}
assert len(back) == len(scrolls) == 97, len(back)
assert back[coord].rstrip() == scroll.rstrip()
print("verified: 97 scrolls; entry 96 scroll round-trips")
