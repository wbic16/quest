#!/usr/bin/env python3
"""Hand checks for Paper 081 (Stokes 1997), complementing p082.check."""
import json, re, sys
fails = []
def check(name, cond, detail=""):
    print(("PASS " if cond else "FAIL ") + name + (f" — {detail}" if detail else ""))
    if not cond: fails.append(name)

trk = open("before.phext", encoding="utf-8").read()
check("tracker holds 'Stokes' exactly once (the 1.2.518 clause)",
      trk.count("Stokes") == 1, f"count={trk.count('Stokes')}")
check("tracker holds no 'Donald E. Stokes'", trk.count("Donald E. Stokes") == 0)
check("the one standing is the Pasteur clause",
      "Pasteur's quadrant (Stokes 1997)" in trk)

paper = open("paper.txt", encoding="utf-8").read()
low = paper.lower()
for t in ["phext", "phextura", "exocortex", "mirrorborn", "cyoa", "sbor", "bickford", "coordinate"]:
    check(f"held text: '{t}' absent", low.count(t) == 0, f"count={low.count(t)}")
occ = [m.start() for m in re.finditer("scroll", low)]
ctx = paper[max(0, occ[0]-60):occ[0]+20].replace("\n", " ") if occ else ""
check("held text: 'scroll' occurs once, in the pass's own Part E framing",
      len(occ) == 1 and "concept scroll" in ctx, ctx)

flat = " ".join(paper.split())
anchors = [flat.index("more realistic view"),
           flat.index("Edison gave five years"),
           flat.index("success of research directed")]
check("verbatim fragments stand in page order (p.2 < p.24 < p.103)",
      anchors == sorted(anchors))
extents = {v for v in (180, 196, 200) if str(v) in paper}
check("the three recorded extents are pairwise distinct and all held",
      extents == {180, 196, 200}, f"{sorted(extents)}")

rows = [json.loads(l) for l in open("../network/queue.jsonl")]
check("queue rows == 624", len(rows) == 624)
by = {r["rank"]: r for r in rows}
check("rank 48 marked deferred-no-public-text",
      by[48]["status"] == "deferred-no-public-text")
check("rank 49 still queued at the check", by[49]["status"] == "queued")
check("rank 50 stands non-work", by[50]["status"] == "non-work")
print("FAILURES:", fails if fails else "none")
sys.exit(1 if fails else 0)
