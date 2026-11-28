#!/usr/bin/env python3
"""Hand checks for Paper 084 (Li, Liu & Yu 2021),
complementing p085.check."""
import json, sys
fails = []
def check(name, cond, detail=""):
    print(("PASS " if cond else "FAIL ") + name + (f" — {detail}" if detail else ""))
    if not cond: fails.append(name)

paper = open("paper.txt", encoding="utf-8").read()

# The section map closes: five numbered sections plus the
# unnumbered introduction, as the census reads them.
for head in ["1. Tempered $E$ -distributions supported in a subanalytic submanifold",
             "2. Bruhat filtration",
             "3. Casselman-Jacquet modules",
             "4. A comparison result on nilpotent homogeneous affine variety",
             "5. Casselman’s comparison theorem",
             "5.1. Comparison theorems", "5.2. Closedness"]:
    check(f"section head stands: {head[:44]}", paper.count(head) == 1)

# Designed items, each exactly once
slips = {
  "S1 introduction's 'complexfied'": "complexfied",
  "S2 sec.2's 'Buhat filtration'": "Buhat filtration",
  "S3 sec.3's 'nilpotnet elements'": "nilpotnet",
  "S4 sec.3's 'the fuctor'": "the fuctor",
  "S5 introduction's 'Schwarz distributions'": "Schwarz distributions",
  "S6 Lemma 2.4's 'follows form (5)'": "follows form (5)",
  "S7 sec.3's 'if follows that'": "if follows that",
  "S8 sec.5.2's mis-pointed 'In the following Theorem 5.2'":
    "In the following Theorem 5.2, we show that each",
}
for name, frag in slips.items():
    check(name, paper.count(frag) == 1, f"count={paper.count(frag)}")

# The bibliography: the refs leg parsed all 22 entries
refs = open("prep-refs.txt", encoding="utf-8").read()
check("bibliography entries parsed == 22", refs.startswith("references: 22"))
check("ref [22] is Wallach's arXiv:1403.3658",
      "1403.3658" in open("prep-frontier.txt", encoding="utf-8").read())

# The frontier, hand-verified entire against the queue
q = [json.loads(l) for l in open("../network/queue.jsonl")]
by = {r["rank"]: r for r in q}
inqueue = {1: 56, 7: 63, 8: 59, 9: 68, 10: 65, 12: 60, 19: 58, 20: 64, 21: 61}
for ref, rank in inqueue.items():
    check(f"bibliography [{ref}] already queued at rank {rank}",
          by[rank]["status"] == "queued", by[rank]["key"][:50])
check("rank 68 is Casselman-Osborne (ref [9]), not ref [6]",
      "Osborne" in by[68]["authors"])
check("ref [6] (Casselman's solo ICM address) stands nowhere in the queue",
      not any("Jacquet modules for real reductive groups" in (r.get("title") or "")
              for r in q))
check("ref [2] (Bernstein-Kroetz) stands nowhere in the queue",
      not any("Smooth Fréchet globalizations" in (r.get("title") or "")
              or "Smooth Frechet globalizations" in (r.get("title") or "")
              for r in q))
check("22 = 9 in-queue + 0 filed + 13 new", 9 + 0 + 13 == 22)

# The citing record and the queue
citing = open("citing036.txt", encoding="utf-8").read()
check("Paper 036's body spends [LLY21] for a direct proof",
      citing.count("gave a direct proof using distributions") == 1)
check("Paper 036's bibliography entry is this work, journal form",
      citing.count("Represent. Theory 25 (2021), 994–1020") == 1)
check("queue rows == 624", len(q) == 624)
check("rank 53 is the mention record, still queued at the check",
      by[53]["status"] == "queued" and by[53]["key"] == "m:liu||2021")
check("rank 53 is cited by Chapter 54 alone",
      by[53]["cited_by_chapters"] == [54])
check("rank 55 is the same work under its bibliography key, untouched",
      by[55]["status"] == "queued" and by[55]["key"].startswith("w:li|2021"))

# The tracker before this filing
trk = open("before.phext", encoding="utf-8").read()
check("'Ning Li' stands 0 times (new to the book)", trk.count("Ning Li") == 0)
check("'Gang Liu' stands 0 times (new to the book)", trk.count("Gang Liu") == 0)
check("'Jun Yu' stands 20 times", trk.count("Jun Yu") == 20,
      f"count={trk.count('Jun Yu')}")
check("'Li-Liu-Yu' stands 3 times", trk.count("Li-Liu-Yu") == 3)

# Author check leg 1: the held text's terms
for term in ["phext", "phextura", "exocortex", "mirrorborn",
             "cyoa", "bickford", "scroll", "coordinate"]:
    check(f"held text holds no '{term}'", paper.lower().count(term) == 0)
check("'sbor' stands only inside 'Osborne'",
      paper.count("sbor") == 1 and "Osborne" in paper)

print("FAILURES:", fails if fails else "none")
sys.exit(1 if fails else 0)
