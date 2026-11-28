"""Build the Paper 071 mastery artifacts:
1. mastery-source.pre071.json — the P070 pre-source (62 entries)
   plus entry 63 appended from p070/mastery63_text.txt.
2. mastery-push/mastery.phext — the P070 published mastery
   phext plus entry 64's scroll at 1.1.1/1.1.1/1.1.65, in the
   house's journal form.
Verifies scroll count and the appended scroll's text after the
build. Mirrors the P070 pass's machinery."""
import json, sys
from pathlib import Path

sys.path.insert(0, str(Path.home() / "workspace" / "phext"))
sys.path.insert(0, str(Path.home() / "workspace" / "research-tracker" / "phextura"))
from parse_phext import parse  # noqa: E402
import convert as C  # noqa: E402

P70 = Path.home() / "workspace" / "thirst-quest" / "p070"
P71 = Path.home() / "workspace" / "thirst-quest" / "p071"

# 1. Pre-071 source: 62 entries + entry 63.
src = json.loads((P70 / "mastery-source.pre070.json").read_text())
assert len(src["entries"]) == 62, len(src["entries"])
src["entries"].append({
    "paper": "Evaluating Large Language Models Trained on Code",
    "arxiv": "arXiv:2107.03374v2 (submitted 2021-07-07)",
    "date": "2026-11-25",
    "text": (P70 / "mastery63_text.txt").read_text(),
})
(P71 / "mastery-source.pre071.json").write_text(json.dumps(src, indent=1))
print("pre071 source entries:", len(src["entries"]))

# 2. Mastery phext: append entry 64's scroll.
scrolls = {C.coord_tuple(c): t for c, t in parse(str(P70 / "mastery-push" / "mastery.phext"))}
print("p070 mastery scrolls:", len(scrolls))
coord = (1, 1, 1, 1, 1, 1, 1, 1, 65)
assert coord not in scrolls
entry_text = (P71 / "mastery64_text.txt").read_text().rstrip() + "\n"
scroll = (
    "# Journal 64 — Program Synthesis with Large Language Models — Austin et al.\n\n"
    "Paper: Program Synthesis with Large Language Models — Austin et al.\n"
    "arXiv: arXiv:2108.07732v1 (submitted 2021-08-16)\n"
    "Absorbed: 2026-11-25\n\n"
    + entry_text
)
scrolls[coord] = scroll
out = C.implode(scrolls)
dest = P71 / "mastery-push" / "mastery.phext"
dest.parent.mkdir(exist_ok=True)
dest.write_bytes(out)
print("wrote", dest, len(out), "bytes")

# Verify by reparse.
back = {C.coord_tuple(c): t for c, t in parse(str(dest))}
assert len(back) == len(scrolls) == 65, len(back)
assert back[coord].rstrip() == scroll.rstrip()
print("verified: 65 scrolls; entry 64 scroll round-trips")
