#!/usr/bin/env python3
"""Hand checks for Paper 085 (Chen & Sun 2021/2026),
complementing p086.check."""
import json, sys
fails = []
def check(name, cond, detail=""):
    print(("PASS " if cond else "FAIL ") + name + (f" — {detail}" if detail else ""))
    if not cond: fails.append(name)

paper = open("paper.txt", encoding="utf-8").read()

# The section map closes: eight numbered sections plus
# Borel's lemma and the proof section, as the census reads.
for head in ["1. Introduction",
             "2. Preliminaries on some function spaces",
             "3. Representations and homogeneous tempered vector bundles",
             "4. A proof of Theorem 1.4",
             "5. Schwartz homologies",
             "6. Schwartz sections and Schwartz inductions",
             "7. More on Schwartz homologies",
             "8. Automatic extensions",
             "8.1. Borel’s lemma",
             "8.2. A proof of Theorem 1.13",
             "5.3. Schwartz homologies",
             "7.2. Shapiro’s lemma",
             "7.4. Schwartz homologies and $(\\mathfrak{g},K)$ -homologies"]:
    check(f"section head stands once: {head[:44]}", paper.count(head) == 1,
          f"count={paper.count(head)}")

# Designed items, at their measured counts
slips = {
  "S1 sec.6.3's 'Frobenious' (3 stands: the head and two spends; "
  "'Frobenius' spelled right 6 times elsewhere)": ("Frobenious", 3),
  "S2 sec.2.2's 'liner family'": ("called a liner family", 1),
  "S3 sec.1.5's 'indued representation'":
    ("the Schwartz indued representation", 1),
  "S4 the remark's 'If fact'": ("If fact, (20) holds", 1),
  "S5 cor.7.8's 'non-necessary Hausdorff'": ("non-necessary Hausdorff", 1),
  "S6 the raw 'bibref' artifact in Prop 7.11's proof": ("bibref", 1),
}
for name, (frag, want) in slips.items():
    check(name, paper.count(frag) == want, f"count={paper.count(frag)}")
check("'Frobenius' spelled correctly stands 6 times",
      paper.count("Frobenius") == 6, f"count={paper.count('Frobenius')}")
check("the correction's trace stands in the acknowledgements",
      paper.count("mistakes in Theorem 1.15 and Proposition 7.11 "
                  "in the published version") == 1)
check("Props 8.2 and 8.3 stand as Borel's lemma",
      paper.count("Proposition 8.2.") == 1
      and paper.count("Proposition 8.3.") == 1
      and paper.count("This is a form of Borel’s lemma") == 1
      and paper.count("This is also a part of Borel’s lemma") == 1)

# The bibliography: the refs leg parsed all 32 entries
refs = open("prep-refs.txt", encoding="utf-8").read()
check("bibliography entries parsed == 32", refs.startswith("references: 32"))
check("ref [32] is Wallach's LNM chapter (frontier's tail)",
      "asymptotic expansions of generalized matrix"
      in open("prep-frontier.txt", encoding="utf-8").read())

# The frontier, hand-verified entire against the queue
q = [json.loads(l) for l in open("../network/queue.jsonl")]
by = {r["rank"]: r for r in q}
check("bibliography [1] already queued at rank 57 (Aizenbud-Gourevitch)",
      by[57]["status"] == "queued" and "Aizenbud" in by[57]["authors"])
check("bibliography [10] already queued at rank 59 (Casselman-Hecht-Milicic)",
      by[59]["status"] == "queued" and "Hecht" in by[59]["authors"])
check("bibliography [18] already queued twice (ranks 271 and 311, "
      "the Grothendieck memoir under two year keys)",
      by[271]["title"].startswith("Produits tensoriels")
      and by[311]["title"].startswith("Produits tensoriels"))
check("bibliography [19] already queued at rank 296 (EGA III)",
      by[296]["title"].startswith("Éléments de géométrie algébrique: III"))
check("rank 295 is EGA II, not this work's [19]",
      by[295]["title"].startswith("Éléments de géométrie algébrique: II"))
check("rank 66 is Stafford-Wallach (1982), not this work's [32]",
      "Stafford" in by[66]["authors"])
check("the queue's Bourbaki records are other volumes, not [7] Integration VI",
      "Integration" not in (by[152]["title"] or "")
      and "Integration" not in (by[496]["title"] or ""))
check("bibliography [28] (Sun, Almost linear Nash groups) stands "
      "nowhere in the queue as its own record",
      not any((r.get("title") or "") == "Almost linear Nash groups" for r in q))
check("32 = 4 in-queue + 0 filed + 28 new", 4 + 0 + 28 == 32)

# The citing record and the queue
citing = open("citing036.txt", encoding="utf-8").read()
citing_flat = " ".join(citing.split())
check("Paper 036's body spends [CS21] for the Borel lemma",
      citing.count("follow from the Borel lemma") == 1)
check("Paper 036's bibliography entry is this work, journal form",
      citing_flat.count("J. Funct. Anal. 280 (2021), no. 7, "
                        "Art. ID 108817, 50 pp.") == 1)
check("queue rows == 624", len(q) == 624)
check("rank 54 is this work's record, still queued at the check",
      by[54]["status"] == "queued" and by[54]["key"].startswith("w:chen|2021"))
check("rank 54 is cited by Chapter 54 alone",
      by[54]["cited_by_chapters"] == [54])

# The tracker before this filing
trk = open("before.phext", encoding="utf-8").read()
check("'Yangyang Chen' stands 0 times (new to the book)",
      trk.count("Yangyang Chen") == 0)
check("'Binyong Sun' stands 0 times (new to the book)",
      trk.count("Binyong Sun") == 0)
check("'Chen-Sun' stands once (101.3.1's frontier record)",
      trk.count("Chen-Sun") == 1)
check("'Schwartz homologies' stands 3 times (100.3.1, 101.1.5, 101.3.1)",
      trk.count("Schwartz homologies") == 3)

# Author check leg 1: the held text's terms
for term in ["phext", "phextura", "exocortex", "mirrorborn",
             "cyoa", "bickford", "scroll", "coordinate"]:
    check(f"held text holds no '{term}'", paper.lower().count(term) == 0)
check("'sbor' stands nowhere in the held text at all",
      paper.lower().count("sbor") == 0)

print("FAILURES:", fails if fails else "none")
sys.exit(1 if fails else 0)
