"""Build the Paper 072 mastery artifacts:
1. mastery-source.pre072.json — the P071 pre-source (63 entries)
   plus entry 64 appended from p071/mastery64_text.txt.
2. mastery-push/mastery.phext — the P071 published mastery
   phext plus entry 65's scroll at 1.1.1/1.1.1/1.1.66, in the
   house's journal form.
Verifies scroll count and the appended scroll's text after the
build. Mirrors the P071 pass's machinery."""
import json, sys
from pathlib import Path

sys.path.insert(0, str(Path.home() / "workspace" / "phext"))
sys.path.insert(0, str(Path.home() / "workspace" / "research-tracker" / "phextura"))
from parse_phext import parse  # noqa: E402
import convert as C  # noqa: E402

P71 = Path.home() / "workspace" / "thirst-quest" / "p071"
P72 = Path.home() / "workspace" / "thirst-quest" / "p072"

# 1. Pre-072 source: 63 entries + entry 64.
src = json.loads((P71 / "mastery-source.pre071.json").read_text())
assert len(src["entries"]) == 63, len(src["entries"])
src["entries"].append({
    "paper": "Program Synthesis with Large Language Models",
    "arxiv": "arXiv:2108.07732v1 (submitted 2021-08-16)",
    "date": "2026-11-25",
    "text": (P71 / "mastery64_text.txt").read_text(),
})
(P72 / "mastery-source.pre072.json").write_text(json.dumps(src, indent=1))
print("pre072 source entries:", len(src["entries"]))

# 2. Mastery phext: append entry 65's scroll.
scrolls = {C.coord_tuple(c): t for c, t in parse(str(P71 / "mastery-push" / "mastery.phext"))}
print("p071 mastery scrolls:", len(scrolls))
coord = (1, 1, 1, 1, 1, 1, 1, 1, 66)
assert coord not in scrolls
entry_text = (P72 / "mastery65_text.txt").read_text().rstrip() + "\n"
scroll = (
    "# Journal 65 — Training Verifiers to Solve Math Word Problems — Cobbe et al.\n\n"
    "Paper: Training Verifiers to Solve Math Word Problems — Cobbe et al.\n"
    "arXiv: arXiv:2110.14168v2 (submitted 2021-10-27)\n"
    "Absorbed: 2026-11-25\n\n"
    + entry_text
)
scrolls[coord] = scroll
out = C.implode(scrolls)
dest = P72 / "mastery-push" / "mastery.phext"
dest.parent.mkdir(exist_ok=True)
dest.write_bytes(out)
print("wrote", dest, len(out), "bytes")

# Verify by reparse.
back = {C.coord_tuple(c): t for c, t in parse(str(dest))}
assert len(back) == len(scrolls) == 66, len(back)
assert back[coord].rstrip() == scroll.rstrip()
print("verified: 66 scrolls; entry 65 scroll round-trips")
