"""Build the Paper 069 mastery artifacts:
1. mastery-source.pre069.json — the P068 pre-source (60 entries)
   plus entry 61 appended from p068/mastery61_text.txt.
2. mastery-push/mastery.phext — the P068 published mastery
   phext plus entry 62's scroll at 1.1.1/1.1.1/1.1.63, in the
   house's journal form.
Verifies scroll count and the appended scroll's text after the
build. Mirrors the P068 pass's machinery."""
import json, sys
from pathlib import Path

sys.path.insert(0, str(Path.home() / "workspace" / "phext"))
sys.path.insert(0, str(Path.home() / "workspace" / "research-tracker" / "phextura"))
from parse_phext import parse  # noqa: E402
import convert as C  # noqa: E402

P68 = Path.home() / "workspace" / "thirst-quest" / "p068"
P69 = Path.home() / "workspace" / "thirst-quest" / "p069"

# 1. Pre-069 source: 60 entries + entry 61.
src = json.loads((P68 / "mastery-source.pre068.json").read_text())
assert len(src["entries"]) == 60, len(src["entries"])
src["entries"].append({
    "paper": "Classifier-Free Diffusion Guidance",
    "arxiv": "arXiv:2207.12598v1 (submitted 2022-07-26)",
    "date": "2026-11-25",
    "text": (P68 / "mastery61_text.txt").read_text(),
})
(P69 / "mastery-source.pre069.json").write_text(json.dumps(src, indent=1))
print("pre069 source entries:", len(src["entries"]))

# 2. Mastery phext: append entry 62's scroll.
scrolls = {C.coord_tuple(c): t for c, t in parse(str(P68 / "mastery-push" / "mastery.phext"))}
print("p068 mastery scrolls:", len(scrolls))
coord = (1, 1, 1, 1, 1, 1, 1, 1, 63)
assert coord not in scrolls
entry_text = (P69 / "mastery62_text.txt").read_text().rstrip() + "\n"
scroll = (
    "# Journal 62 — Analog Bits: Generating Discrete Data using Diffusion "
    "Models with Self-Conditioning — Chen, Zhang & Hinton\n\n"
    "Paper: Analog Bits: Generating Discrete Data using Diffusion Models "
    "with Self-Conditioning — Chen, Zhang & Hinton\n"
    "arXiv: arXiv:2208.04202v2 (submitted 2022-08-08; v2 revised 2023-03-01)\n"
    "Absorbed: 2026-11-25\n\n"
    + entry_text
)
scrolls[coord] = scroll
out = C.implode(scrolls)
dest = P69 / "mastery-push" / "mastery.phext"
dest.write_bytes(out)
print("wrote", dest, len(out), "bytes")

# Verify by reparse.
back = {C.coord_tuple(c): t for c, t in parse(str(dest))}
assert len(back) == len(scrolls) == 63, len(back)
assert back[coord].rstrip() == scroll.rstrip()
print("verified: 63 scrolls; entry 62 scroll round-trips")
