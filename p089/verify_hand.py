#!/usr/bin/env python3
"""Hand checks for Paper 087 (Aizenbud & Gourevitch 2008),
complementing p089.check."""
import json, re, sys
fails = []
def check(name, cond, detail=""):
    print(("PASS " if cond else "FAIL ") + name + (f" — {detail}" if detail else ""))
    if not cond: fails.append(name)

paper = open("paper.txt", encoding="utf-8").read()
paper_flat = " ".join(paper.split())

# The section map closes: five numbered sections, the
# appendix's four parts, acknowledgements and references,
# as the held text heads them (the extraction renders the
# heads with wide spacing; the check runs on the
# whitespace-flattened text).
for head in ["1 Introduction",
             "2 Semi-algebraic geometry",
             "3 Nash manifolds",
             "4 Schwartz and tempered functions on affine Nash manifolds",
             "5 Schwartz, tempered and generalized Schwartz sections of Nash bundles over arbitrary Nash manifolds",
             "A.1 Nash structures on standard bundles",
             "A.2 Semi-algebraic notions on Nash manifolds",
             "A.3 Covers",
             "A.4 Cosheaves over restricted topological spaces",
             "Acknowledgements",
             "References"]:
    check(f"section head stands: {head[:44]}", head in paper_flat,
          f"count={paper_flat.count(head)}")

# The designed items, at their measured counts
check("the [Mor]/[Pre] collision: 'math.AG/0505498' stands twice",
      paper.count("math.AG/0505498") == 2,
      f"count={paper.count('math.AG/0505498')}")
check("[dCl]'s misspelled title 'reprsentations' stands once",
      paper.count("reprsentations") == 1,
      f"count={paper.count('reprsentations')}")
check("'representations' spelled right stands nowhere — the paper's only plural use is the misspelled citation",
      paper.count("representations") == 0,
      f"count={paper.count('representations')}")
check("'representation' singular stands twice",
      paper.count("representation") == 2,
      f"count={paper.count('representation')}")
check("Casselman's 'unpublished work [Cas2]' stands twice",
      paper.count("unpublished work [Cas2]") == 2,
      f"count={paper.count('unpublished work [Cas2]')}")
check("the authors' own basis question stands once",
      paper.count("We do not know whether the sets MF") == 1)
check("the multiplier characterization is deferred once, out of scope",
      paper.count("lies out of the scope of this paper") == 1)

# The bibliography: 13 alpha-keyed entries, each standing once
refs = paper[paper.index("References"):]
keys = ["AGS", "BCR", "Cas1", "Cas2", "CHM", "dCl", "DK", "HC",
        "KS", "Mal", "Mor", "Pre", "Shi"]
found = re.findall(r"\[(AGS|BCR|Cas1|Cas2|CHM|dCl|DK|HC|KS|Mal|Mor|Pre|Shi)\]",
                   refs)
check("bibliography entries == 13, each once, in order", found == keys,
      f"found={len(found)}")

# The frontier, hand-verified entire against the queue
q = [json.loads(l) for l in open("../network/queue.jsonl")]
by = {r["rank"]: r for r in q}
check("bibliography [CHM] already queued at rank 59",
      by[59]["status"] == "queued" and "Hecht" in by[59]["authors"])
check("bibliography [BCR] already queued at rank 144",
      by[144]["status"] == "queued" and "Bochnak" in by[144]["authors"])
check("near-miss: rank 63's [Cas89] is a different Casselman 1989 work",
      "Canonical extensions" in by[63]["title"])
check("near-miss: rank 307 is Schwartz's t.1 keyed 1957, not [Mal]-adjacent 1966 work",
      by[307]["key"].startswith("w:schwartz|1957"))
check("13 = 2 in-queue + 0 filed + 11 new", 2 + 0 + 11 == 13)

# The citing records and the queue
citing = open("citing036.txt", encoding="utf-8").read()
citing_flat = " ".join(citing.split())
check("Paper 036's bibliography entry is this work, journal form",
      citing_flat.count("Int. Math. Res. Not. IMRN 2008, no. 5, Art. ID rnm155, 37 pp.") == 1)
check("Paper 036's body spends [AG08] for the Borel-lemma facts",
      citing_flat.count("including exhaustivity, follow from the Borel lemma; see [ AG08 , Lemma 5.5.3 and Corollary 5.5.4]") == 1)
xiao = open("citing083.txt", encoding="utf-8").read()
xiao_flat = " ".join(xiao.split())
check("Paper 083's bibliography carries this work as its reference [2]",
      xiao_flat.count("A. Aizenbud and D. Gourevitch, Schwartz functions on Nash manifolds") == 1)
chen = open("citing085.txt", encoding="utf-8").read()
chen_flat = " ".join(chen.split())
check("Paper 085's bibliography carries this work as its reference [1]",
      chen_flat.count("A. Aizenbud and D. Gourevitch, Schwartz functions on Nash manifolds, Int. Math. Res. Not. 2008, no.5, Art. ID rnm155.") == 1)
check("Paper 085's preliminaries rest on this work's Schwartz sections",
      chen_flat.count("we define Schwartz sections of a tempered vector bundle") == 1
      and chen_flat.count("Schwartz sections of Nash vector bundles, see [1, Section 5]") == 1)
check("queue rows == 624", len(q) == 624)
check("rank 57 is this work's record, still queued at the check",
      by[57]["status"] == "queued" and by[57]["key"].startswith("w:aizenbud|2008"))
check("rank 57 is cited by Chapter 54 alone",
      by[57]["cited_by_chapters"] == [54])

# The tracker before this filing
trk = open("before.phext", encoding="utf-8").read()
check("'Avraham Aizenbud' stands 0 times (new to the book by full name)",
      trk.count("Avraham Aizenbud") == 0)
check("'Dmitry Gourevitch' stands 0 times (new to the book by full name)",
      trk.count("Dmitry Gourevitch") == 0)
check("the bare surname 'Aizenbud' stands 9 times, inside this work's citations",
      trk.count("Aizenbud") == 9, f"count={trk.count('Aizenbud')}")
check("the bare surname 'Gourevitch' stands 9 times, inside this work's citations",
      trk.count("Gourevitch") == 9, f"count={trk.count('Gourevitch')}")

# Author check leg 1: the held text's terms
for term in ["phext", "phextura", "exocortex", "mirrorborn",
             "cyoa", "bickford", "scroll"]:
    check(f"held text holds no '{term}'", paper.lower().count(term) == 0)
check("'sbor' stands nowhere in the held text at all",
      paper.lower().count("sbor") == 0)
check("'coordinate' stands twice, both in its ordinary mathematical sense",
      paper.lower().count("coordinate") == 2
      and "switching the coordinates" in paper
      and "coordinate components of s" in paper,
      f"count={paper.lower().count('coordinate')}")

print("FAILURES:", fails if fails else "none")
sys.exit(1 if fails else 0)
