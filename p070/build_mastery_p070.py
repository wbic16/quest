"""Build the Paper 070 mastery artifacts:
1. mastery-source.pre070.json — the P069 pre-source (61 entries)
   plus entry 62 appended from p069/mastery62_text.txt.
2. mastery-push/mastery.phext — the P069 published mastery
   phext plus entry 63's scroll at 1.1.1/1.1.1/1.1.64, in the
   house's journal form.
Verifies scroll count and the appended scroll's text after the
build. Mirrors the P069 pass's machinery."""
import json, sys
from pathlib import Path

sys.path.insert(0, str(Path.home() / "workspace" / "phext"))
sys.path.insert(0, str(Path.home() / "workspace" / "research-tracker" / "phextura"))
from parse_phext import parse  # noqa: E402
import convert as C  # noqa: E402

P69 = Path.home() / "workspace" / "thirst-quest" / "p069"
P70 = Path.home() / "workspace" / "thirst-quest" / "p070"

# 1. Pre-070 source: 61 entries + entry 62.
src = json.loads((P69 / "mastery-source.pre069.json").read_text())
assert len(src["entries"]) == 61, len(src["entries"])
src["entries"].append({
    "paper": "Analog Bits: Generating Discrete Data using Diffusion Models with Self-Conditioning",
    "arxiv": "arXiv:2208.04202v2 (submitted 2022-08-08)",
    "date": "2026-11-25",
    "text": (P69 / "mastery62_text.txt").read_text(),
})
(P70 / "mastery-source.pre070.json").write_text(json.dumps(src, indent=1))
print("pre070 source entries:", len(src["entries"]))

# 2. Mastery phext: append entry 63's scroll.
scrolls = {C.coord_tuple(c): t for c, t in parse(str(P69 / "mastery-push" / "mastery.phext"))}
print("p069 mastery scrolls:", len(scrolls))
coord = (1, 1, 1, 1, 1, 1, 1, 1, 64)
assert coord not in scrolls
entry_text = (P70 / "mastery63_text.txt").read_text().rstrip() + "\n"
scroll = (
    "# Journal 63 — Evaluating Large Language Models Trained on Code — Chen et al.\n\n"
    "Paper: Evaluating Large Language Models Trained on Code — Chen et al.\n"
    "arXiv: arXiv:2107.03374v2 (submitted 2021-07-07; v2 revised 2021-07-14)\n"
    "Absorbed: 2026-11-25\n\n"
    + entry_text
)
scrolls[coord] = scroll
out = C.implode(scrolls)
dest = P70 / "mastery-push" / "mastery.phext"
dest.parent.mkdir(exist_ok=True)
dest.write_bytes(out)
print("wrote", dest, len(out), "bytes")

# Verify by reparse.
back = {C.coord_tuple(c): t for c, t in parse(str(dest))}
assert len(back) == len(scrolls) == 64, len(back)
assert back[coord].rstrip() == scroll.rstrip()
print("verified: 64 scrolls; entry 63 scroll round-trips")
