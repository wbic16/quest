"""Build the Paper 073 mastery artifacts:
1. mastery-source.pre073.json — the P072 pre-source (64 entries)
   plus entry 65 appended from p072/mastery65_text.txt.
2. mastery-push/mastery.phext — the P072 published mastery
   phext plus entry 66's scroll at 1.1.1/1.1.1/1.1.67, in the
   house's journal form.
Verifies scroll count and the appended scroll's text after the
build. Mirrors the P072 pass's machinery."""
import json, sys
from pathlib import Path

sys.path.insert(0, str(Path.home() / "workspace" / "phext"))
sys.path.insert(0, str(Path.home() / "workspace" / "research-tracker" / "phextura"))
from parse_phext import parse  # noqa: E402
import convert as C  # noqa: E402

P72 = Path.home() / "workspace" / "thirst-quest" / "p072"
P73 = Path.home() / "workspace" / "thirst-quest" / "p073"

# 1. Pre-073 source: 64 entries + entry 65.
src = json.loads((P72 / "mastery-source.pre072.json").read_text())
assert len(src["entries"]) == 64, len(src["entries"])
src["entries"].append({
    "paper": "Training Verifiers to Solve Math Word Problems",
    "arxiv": "arXiv:2110.14168v2 (submitted 2021-10-27)",
    "date": "2026-11-25",
    "text": (P72 / "mastery65_text.txt").read_text(),
})
(P73 / "mastery-source.pre073.json").write_text(json.dumps(src, indent=1))
print("pre073 source entries:", len(src["entries"]))

# 2. Mastery phext: append entry 66's scroll.
scrolls = {C.coord_tuple(c): t for c, t in parse(str(P72 / "mastery-push" / "mastery.phext"))}
print("p072 mastery scrolls:", len(scrolls))
coord = (1, 1, 1, 1, 1, 1, 1, 1, 67)
assert coord not in scrolls
entry_text = (P73 / "mastery66_text.txt").read_text().rstrip() + "\n"
scroll = (
    "# Journal 66 — Measuring Massive Multitask Language Understanding — Hendrycks et al.\n\n"
    "Paper: Measuring Massive Multitask Language Understanding — Hendrycks et al.\n"
    "arXiv: arXiv:2009.03300v3 (submitted 2020-09-07)\n"
    "Absorbed: 2026-11-25\n\n"
    + entry_text
)
scrolls[coord] = scroll
out = C.implode(scrolls)
dest = P73 / "mastery-push" / "mastery.phext"
dest.parent.mkdir(exist_ok=True)
dest.write_bytes(out)
print("wrote", dest, len(out), "bytes")

# Verify by reparse.
back = {C.coord_tuple(c): t for c, t in parse(str(dest))}
assert len(back) == len(scrolls) == 67, len(back)
assert back[coord].rstrip() == scroll.rstrip()
print("verified: 67 scrolls; entry 66 scroll round-trips")
