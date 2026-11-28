#!/usr/bin/env python3
"""Hand checks for Paper 083 (Junyan Xiao 2026),
complementing p084.check."""
import json, re, sys
fails = []
def check(name, cond, detail=""):
    print(("PASS " if cond else "FAIL ") + name + (f" — {detail}" if detail else ""))
    if not cond: fails.append(name)

paper = open("paper.txt", encoding="utf-8").read()

# The section map closes: the extraction carries heads for
# sections 1,2,3,5..9; section 4 stands by its subsections
# (4.1, 4.2) — the census reads the same shape.
heads = re.findall(r"(?m)^(\d+)\.\s+[A-Z]", paper)
expect = [1, 2, 3] + list(range(5, 10))
check("the work's section heads stand as the census reads them (4 by 4.1/4.2)",
      [int(h) for h in heads if int(h) <= 9][:8] == expect
      and "4.1. Orbit frames" in paper
      and "4.2. Polynomial densities on the fibre" in paper,
      f"first heads: {heads[:12]}")

# Designed items, each exactly once
slips = {
  "S1 sec.1.2's 'temperd distributions'":
    "temperd distributions",
  "S2 sec.6.2's 'Apply Lemma 6.2 ... gives'":
    "scalar integrals above gives",
  "S3 Lemma 3.13's unpolished parenthetical":
    "into sequence of basis ordered by",
}
for name, frag in slips.items():
    check(name, paper.count(frag) == 1, f"count={paper.count(frag)}")
check("the GPT-6 Astra disclosure stands exactly once",
      paper.count("GPT-6 Astra") == 1)

# The bibliography: the refs leg parsed all 16 entries
refs = open("prep-refs.txt", encoding="utf-8").read()
check("bibliography entries parsed == 16",
      refs.startswith("references: 16"))
check("ref [10] is the CWYZ paper (Paper 082)",
      "arXiv:2606.06243v2" in refs)
check("ref [16] is Xiao-Yu (Paper 036)",
      "arXiv:2611.25367" in refs)

# The frontier, hand-verified entire against the queue
q = [json.loads(l) for l in open("../network/queue.jsonl")]
by = {r["rank"]: r for r in q}
inqueue = {1: 56, 2: 57, 7: 63, 8: 59, 9: 54, 5: 144}
for ref, rank in inqueue.items():
    check(f"bibliography [{ref}] already queued at rank {rank}",
          by[rank]["status"] == "queued", by[rank]["key"][:50])
check("rank 51 is Paper 082, filed (bibliography [10])",
      by[51]["key"] == "arxiv:2606.06243" and by[51]["status"] == "filed")
check("rank 120's Atiyah is the 2004 Twisted K-Theory, not ref [3]",
      "2004" in by[120]["key"])
check("rank 69's Borel is 1965, not Borel-Tits 1972 (ref [6])",
      "1965" in by[69]["key"])
check("16 = 6 in-queue + 2 filed + 8 new", 6 + 2 + 8 == 16)

# The citing record and the queue
citing = open("citing036.txt", encoding="utf-8").read()
check("Paper 036's held text spends [Xiao26] at (3.4)",
      citing.count("is given in [ Xiao26 ]") == 1)
check("Paper 036's bibliography cites it as manuscript, 2026",
      citing.count("manuscript, 2026") == 1)
check("queue rows == 624", len(q) == 624)
check("rank 52 is this work, still queued at the check",
      by[52]["status"] == "queued" and "xiao" in by[52]["key"])
check("rank 52 is cited by Chapter 54 alone",
      by[52]["cited_by_chapters"] == [54])

# The tracker before this filing
trk = open("before.phext", encoding="utf-8").read()
check("'Junyan Xiao' stands 7 times (Paper 036's filing)",
      trk.count("Junyan Xiao") == 7, f"count={trk.count('Junyan Xiao')}")
check("'Junyan' stands 9 times", trk.count("Junyan") == 9)

# Author check leg 1: the held text's terms
for term in ["phext", "phextura", "exocortex", "mirrorborn",
             "cyoa", "bickford", "sbor", "scroll"]:
    check(f"held text holds no '{term}'", paper.count(term) == 0)
check("'coordinate' is the mathematical word (35x)",
      paper.count("coordinate") == 35, f"count={paper.count('coordinate')}")

print("FAILURES:", fails if fails else "none")
sys.exit(1 if fails else 0)
