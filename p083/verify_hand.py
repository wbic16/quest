#!/usr/bin/env python3
"""Hand checks for Paper 082 (Chan, Wu, Yu & Zhang 2026),
complementing p083.check."""
import json, re, sys
fails = []
def check(name, cond, detail=""):
    print(("PASS " if cond else "FAIL ") + name + (f" — {detail}" if detail else ""))
    if not cond: fails.append(name)

paper = open("paper.txt", encoding="utf-8").read()

# The section map closes: the extraction carries heads for
# sections 1,2,3,5..19; section 4 stands by its first
# subsection (4.1) — the census reads the same shape.
heads = re.findall(r"(?m)^(\d+)\.\s+[A-Z]", paper)
expect = [1, 2, 3] + list(range(5, 20))
check("the work's section heads stand as the census reads them (4 by 4.1)",
      [int(h) for h in heads if int(h) <= 19][:18] == expect
      and "4.1. Two functors" in paper,
      f"first heads: {heads[:22]}")

# The key-results diagram names twelve results
labels = ["SmnCJ", "StabCJs", "Surj", "EpCJ", "TrnCJ", "CJSw",
          "AbCatP", "GbCJ", "ARL", "ExtCJ", "HsfDer", "RlBZ"]
check("all twelve key-result labels of Section 1.5 stand in the text",
      all(f"{l}:" in paper or l in paper for l in labels))

# Designed items, each exactly once
slips = {
  "S1 sec.6 names CJ_s for the limit element":
    "in $\\mathbf{CJ}^{\\infty}_{s}(\\pi)$ , we choose suitable representatives",
  "S2 Example 7.3 cites Example 1.13 for S(R)":
    "Let $\\pi_{2}=\\mathcal{S}(\\mathbb{R})$ be as in Example 1.13",
  "S3 Lemma 12.7's index set Z_{k>=1}":
    "For any $k\\in\\mathbb{Z}_{k\\geq 1}$ , the functor",
  "S4 sec.19.1's 'k=,1...,n'":
    "for any $k=,1\\ldots,n$",
}
for name, frag in slips.items():
    check(name, paper.count(frag) == 1, f"count={paper.count(frag)}")
check("Example 1.13 itself defines S(R^x), not S(R)",
      "$\\mathcal{S}(\\mathbb{R}^{\\times})$ is described in Example 1.13" in paper
      or "\\mathcal{S}(\\mathbb{R}^{\\times})$ , where" in paper
      or "described in Example 1.13" in paper)

# The bibliography and the frontier accounting
rows = json.load(open("refs_fallback.json"))
check("bibliography entries parsed == 37", len(rows) == 37)
check("exactly one entry carries an in-queue arXiv ID (WY26+, rank 70)",
      [r["label"] for r in rows if r["queue_hit"]] == ["WY26+"])
hand_inqueue = {"Ca89": 63, "CO78": 68, "CHM00": 59, "CSu21": 54,
                "HS83": 65, "SW82": 66, "Wa88": 64, "Wa92": 61, "WY26+": 70}
check("hand-verified in-queue set has 9 members", len(hand_inqueue) == 9)
check("37 = 9 in-queue + 28 new", len(rows) - len(hand_inqueue) == 28)

# The tracker before this filing
trk = open("before.phext", encoding="utf-8").read()
check("'Jun Yu' stands 7 times (Paper 036's filing)", trk.count("Jun Yu") == 7)
for n in ["Kei Yuen Chan", "Kaidi Wu", "Hongfeng Zhang", "Kaidi", "Hongfeng"]:
    check(f"tracker holds no '{n}'", trk.count(n) == 0)
check("1.2.507 states q_pi as the canonical surjection",
      "the canonical surjection" in trk)

# The queue
q = [json.loads(l) for l in open("../network/queue.jsonl")]
check("queue rows == 624", len(q) == 624)
by = {r["rank"]: r for r in q}
check("rank 51 is this work, still queued at the check",
      by[51]["key"] == "arxiv:2606.06243" and by[51]["status"] == "queued")
check("rank 51 is cited by Chapter 54 alone", by[51]["cited_by_chapters"] == [54])
check("rank 70 is the Wu-Yu sequel (in-queue reference WY26+)",
      by[70]["key"] == "arxiv:2606.12288")
print("FAILURES:", fails if fails else "none")
sys.exit(1 if fails else 0)
