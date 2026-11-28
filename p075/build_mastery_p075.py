"""Build the Paper 075 mastery artifacts:
1. mastery-source.pre075.json — the P074 pre-source (66 entries)
   plus entry 67 appended from p074/mastery67_text.txt.
2. mastery-push/mastery.phext — the P074 published mastery
   phext plus entry 68's scroll at 1.1.1/1.1.1/1.1.69, in the
   house's journal form.
Verifies scroll count and the appended scroll's text after the
build. Mirrors the P074 pass's machinery."""
import json, sys
from pathlib import Path

sys.path.insert(0, str(Path.home() / "workspace" / "phext"))
sys.path.insert(0, str(Path.home() / "workspace" / "research-tracker" / "phextura"))
from parse_phext import parse  # noqa: E402
import convert as C  # noqa: E402

P74 = Path.home() / "workspace" / "thirst-quest" / "p074"
P75 = Path.home() / "workspace" / "thirst-quest" / "p075"

# 1. Pre-075 source: 66 entries + entry 67.
src = json.loads((P74 / "mastery-source.pre074.json").read_text())
assert len(src["entries"]) == 66, len(src["entries"])
src["entries"].append({
    "paper": "PIQA: Reasoning about Physical Commonsense in Natural Language",
    "arxiv": "arXiv:1911.11641v1 (submitted 2019-11-26)",
    "date": "2026-11-25",
    "text": (P74 / "mastery67_text.txt").read_text(),
})
(P75 / "mastery-source.pre075.json").write_text(json.dumps(src, indent=1))
print("pre075 source entries:", len(src["entries"]))

# 2. Mastery phext: append entry 68's scroll.
scrolls = {C.coord_tuple(c): t for c, t in parse(str(P74 / "mastery-push" / "mastery.phext"))}
print("p074 mastery scrolls:", len(scrolls))
coord = (1, 1, 1, 1, 1, 1, 1, 1, 69)
assert coord not in scrolls
entry_text = (P75 / "mastery68_text.txt").read_text().rstrip() + "\n"
scroll = (
    "# Journal 68 — WinoGrande: An Adversarial Winograd Schema Challenge at Scale — Sakaguchi et al.\n\n"
    "Paper: WinoGrande: An Adversarial Winograd Schema Challenge at Scale — Sakaguchi et al.\n"
    "arXiv: arXiv:1907.10641v2 (submitted 2019-07-24)\n"
    "Absorbed: 2026-11-25\n\n"
    + entry_text
)
scrolls[coord] = scroll
out = C.implode(scrolls)
dest = P75 / "mastery-push" / "mastery.phext"
dest.parent.mkdir(exist_ok=True)
dest.write_bytes(out)
print("wrote", dest, len(out), "bytes")

# Verify by reparse.
back = {C.coord_tuple(c): t for c, t in parse(str(dest))}
assert len(back) == len(scrolls) == 69, len(back)
assert back[coord].rstrip() == scroll.rstrip()
print("verified: 69 scrolls; entry 68 scroll round-trips")
