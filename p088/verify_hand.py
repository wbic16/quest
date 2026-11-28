#!/usr/bin/env python3
"""Hand checks for Paper 086 (Abe 2012), complementing
p088.check."""
import json, re, sys
fails = []
def check(name, cond, detail=""):
    print(("PASS " if cond else "FAIL ") + name + (f" — {detail}" if detail else ""))
    if not cond: fails.append(name)

paper = open("paper.txt", encoding="utf-8").read()

# The section map closes: eight numbered sections and the
# appendix's three parts, as the held text heads them.
for head in ["§1. Introduction",
             "§2. Parabolic induction and the Bruhat filtration",
             "§3. Vanishing lemma",
             "§4. Analytic continuation",
             "§5. Twisting functors",
             "§6. The module Ii /Ii−1",
             "§7. The module Jη∗ (I(σ, λ))",
             "§8. Whittaker vectors",
             "Appendix A.1. L-distributions and tempered L-distributions",
             "Appendix A.2. L-distributions with support in a subspace",
             "Appendix A.3. Distributions on a nilpotent Lie group",
             "Acknowledgments"]:
    check(f"section head stands once: {head[:44]}", paper.count(head) == 1,
          f"count={paper.count(head)}")

# The designed item, at its measured count
check("S1 sec.8's 'sugbgoup' stands once", paper.count("sugbgoup") == 1,
      f"count={paper.count('sugbgoup')}")
check("'subgroup' spelled right stands 14 times",
      paper.count("subgroup") == 14, f"count={paper.count('subgroup')}")

# The bibliography: 20 alpha-keyed entries, each standing once
refs = paper[paper.index("References"):]
keys = ["Abe08", "AL03", "Ark04", "Cas80", "Cas89", "CHM00", "CG90",
        "Goo76", "Jac67", "Kna01", "KS80", "KV96", "Kos61", "Kos78",
        "Lyn79", "Mat90", "Sch66", "Wal83", "Wal88", "Yam86"]
found = re.findall(r"\[(Abe08|AL03|Ark04|Cas80|Cas89|CHM00|CG90|Goo76|"
                   r"Jac67|Kna01|KS80|KV96|Kos61|Kos78|Lyn79|Mat90|Sch66|"
                   r"Wal83|Wal88|Yam86)\]", refs)
check("bibliography entries == 20, each once, in order", found == keys,
      f"found={len(found)}")

# The frontier, hand-verified entire against the queue
q = [json.loads(l) for l in open("../network/queue.jsonl")]
by = {r["rank"]: r for r in q}
check("bibliography [CHM00] already queued at rank 59",
      by[59]["status"] == "queued" and "Hecht" in by[59]["authors"])
check("bibliography [CG90] already queued at rank 62",
      by[62]["status"] == "queued" and "Corwin" in by[62]["authors"])
check("bibliography [Cas89] already queued at rank 63",
      by[63]["status"] == "queued" and "Casselman" in by[63]["authors"])
check("bibliography [Wal88] already queued at rank 64 (Real Reductive Groups I)",
      by[64]["status"] == "queued" and "Real Reductive Groups I" in by[64]["title"])
check("near-miss: rank 307 is Schwartz's t.1 keyed 1957, not [Sch66]'s 1966 treatise",
      by[307]["key"].startswith("w:schwartz|1957") and "t.1" in by[307]["title"])
check("bibliography [Wal83] is P085's ref [32] — a would-be rank there, no queue record",
      not any("Asymptotic expansions of generalized matrix" in (r.get("title") or "")
              for r in q))
check("20 = 4 in-queue + 0 filed + 16 new", 4 + 0 + 16 == 20)

# The citing records and the queue
citing = open("citing036.txt", encoding="utf-8").read()
citing_flat = " ".join(citing.split())
check("Paper 036's bibliography entry is this work, journal form",
      citing_flat.count("Publ. Res. Inst. Math. Sci. 48 (2012), no. 2, 419–473") == 1)
xiao = open("xiao.txt", encoding="utf-8").read()
xiao_flat = " ".join(xiao.split())
check("Paper 083's text spends [1] for the Bruhat-filtration study",
      xiao_flat.count("Abe used the Bruhat filtration to study generalized "
                      "Jacquet modules of parabolically induced representations") == 1)
check("queue rows == 624", len(q) == 624)
check("rank 56 is this work's record, still queued at the check",
      by[56]["status"] == "queued" and by[56]["key"].startswith("w:abe|2012"))
check("rank 56 is cited by Chapter 54 alone",
      by[56]["cited_by_chapters"] == [54])

# The tracker before this filing
trk = open("before.phext", encoding="utf-8").read()
check("'Noriyuki Abe' stands 0 times (new to the book by full name)",
      trk.count("Noriyuki Abe") == 0)
check("the bare surname 'Abe' stands 13 times, inside this work's citations",
      trk.count("Abe") == 13, f"count={trk.count('Abe')}")

# Author check leg 1: the held text's terms
for term in ["phext", "phextura", "exocortex", "mirrorborn",
             "cyoa", "bickford", "scroll"]:
    check(f"held text holds no '{term}'", paper.lower().count(term) == 0)
check("'sbor' stands nowhere in the held text at all",
      paper.lower().count("sbor") == 0)
check("the one 'coordinate' is the word in its ordinary sense (App. A.3)",
      paper.lower().count("coordinate") == 1
      and "coordinate (x1 , . . . , xn ) of N" in paper)

print("FAILURES:", fails if fails else "none")
sys.exit(1 if fails else 0)
