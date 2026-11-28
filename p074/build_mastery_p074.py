"""Build the Paper 074 mastery artifacts:
1. mastery-source.pre074.json — the P073 pre-source (65 entries)
   plus entry 66 appended from p073/mastery66_text.txt.
2. mastery-push/mastery.phext — the P073 published mastery
   phext plus entry 67's scroll at 1.1.1/1.1.1/1.1.68, in the
   house's journal form.
Verifies scroll count and the appended scroll's text after the
build. Mirrors the P073 pass's machinery."""
import json, sys
from pathlib import Path

sys.path.insert(0, str(Path.home() / "workspace" / "phext"))
sys.path.insert(0, str(Path.home() / "workspace" / "research-tracker" / "phextura"))
from parse_phext import parse  # noqa: E402
import convert as C  # noqa: E402

P73 = Path.home() / "workspace" / "thirst-quest" / "p073"
P74 = Path.home() / "workspace" / "thirst-quest" / "p074"

# 1. Pre-074 source: 65 entries + entry 66.
src = json.loads((P73 / "mastery-source.pre073.json").read_text())
assert len(src["entries"]) == 65, len(src["entries"])
src["entries"].append({
    "paper": "Measuring Massive Multitask Language Understanding",
    "arxiv": "arXiv:2009.03300v3 (submitted 2020-09-07)",
    "date": "2026-11-25",
    "text": (P73 / "mastery66_text.txt").read_text(),
})
(P74 / "mastery-source.pre074.json").write_text(json.dumps(src, indent=1))
print("pre074 source entries:", len(src["entries"]))

# 2. Mastery phext: append entry 67's scroll.
scrolls = {C.coord_tuple(c): t for c, t in parse(str(P73 / "mastery-push" / "mastery.phext"))}
print("p073 mastery scrolls:", len(scrolls))
coord = (1, 1, 1, 1, 1, 1, 1, 1, 68)
assert coord not in scrolls
entry_text = (P74 / "mastery67_text.txt").read_text().rstrip() + "\n"
scroll = (
    "# Journal 67 — PIQA: Reasoning about Physical Commonsense in Natural Language — Bisk et al.\n\n"
    "Paper: PIQA: Reasoning about Physical Commonsense in Natural Language — Bisk et al.\n"
    "arXiv: arXiv:1911.11641v1 (submitted 2019-11-26)\n"
    "Absorbed: 2026-11-25\n\n"
    + entry_text
)
scrolls[coord] = scroll
out = C.implode(scrolls)
dest = P74 / "mastery-push" / "mastery.phext"
dest.parent.mkdir(exist_ok=True)
dest.write_bytes(out)
print("wrote", dest, len(out), "bytes")

# Verify by reparse.
back = {C.coord_tuple(c): t for c, t in parse(str(dest))}
assert len(back) == len(scrolls) == 68, len(back)
assert back[coord].rstrip() == scroll.rstrip()
print("verified: 68 scrolls; entry 67 scroll round-trips")
