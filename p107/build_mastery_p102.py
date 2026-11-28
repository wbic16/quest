#!/usr/bin/env python3
"""Build the Paper 102 mastery artifacts:
1. mastery-source.pre102.json — the P101 pre-source (93 entries)
   plus entry 94 appended from p106/texts/mastery94_text.txt,
   giving 94 entries.
2. mastery-push/mastery.phext — the P101 published mastery
   phext plus entry 95's scroll at 1.1.1/1.1.1/1.1.96, in the
   house's journal form.
Verifies scroll count and the appended scroll's text after the
build. Mirrors build_mastery_p101.py."""
import json, sys
from pathlib import Path

sys.path.insert(0, str(Path.home() / "workspace" / "phext"))
sys.path.insert(0, str(Path.home() / "workspace" / "research-tracker" / "phextura"))
from parse_phext import parse  # noqa: E402
import convert as C  # noqa: E402

P106 = Path.home() / "workspace" / "thirst-quest" / "p106"
P107 = Path.home() / "workspace" / "thirst-quest" / "p107"

# 1. Pre-102 source: 93 entries + entry 94.
src = json.loads((P106 / "mastery-source.pre101.json").read_text())
assert len(src["entries"]) == 93, len(src["entries"])
src["entries"].append({
    "paper": "Ergodicity, CLT and asymptotic maximum of the Airy_1 process",
    "arxiv": "2311.11217",
    "date": "2026-11-25",
    "text": (P106 / "texts" / "mastery94_text.txt").read_text(),
})
(P107 / "mastery-source.pre102.json").write_text(json.dumps(src, indent=1))
print("pre102 source entries:", len(src["entries"]))

# 2. Mastery phext: append entry 95's scroll.
scrolls = {C.coord_tuple(c): t for c, t in parse(str(P106 / "mastery-push" / "mastery.phext"))}
print("p101 mastery scrolls:", len(scrolls))
coord = (1, 1, 1, 1, 1, 1, 1, 1, 96)
assert coord not in scrolls
entry_text = (P107 / "texts" / "mastery95_text.txt").read_text().rstrip() + "\n"
scroll = (
    "# Journal 95 — Continuous Latent Diffusion Language Model — Guo et al.\n\n"
    "Paper: Continuous Latent Diffusion Language Model — Hongcan Guo, Qinyu Zhao, Yian Zhao, Shen Nie, Rui Zhu, Qiushan Guo, Feng Wang, Tao Yang, Hengshuang Zhao, Guoqiang Wei and Yan Zeng\n"
    "arXiv: 2605.06548\n"
    "Absorbed: 2026-11-25\n\n"
    + entry_text
)
scrolls[coord] = scroll
out = C.implode(scrolls)
dest = P107 / "mastery-push" / "mastery.phext"
dest.parent.mkdir(exist_ok=True)
dest.write_bytes(out)
print("wrote", dest, len(out), "bytes")

# Verify by reparse.
back = {C.coord_tuple(c): t for c, t in parse(str(dest))}
assert len(back) == len(scrolls) == 96, len(back)
assert back[coord].rstrip() == scroll.rstrip()
print("verified: 96 scrolls; entry 95 scroll round-trips")
