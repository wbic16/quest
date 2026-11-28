#!/usr/bin/env python3
"""Hand checks for Paper 088 (Vogan 2008), complementing
p090.check."""
import json, re, sys
fails = []
def check(name, cond, detail=""):
    print(("PASS " if cond else "FAIL ") + name + (f" — {detail}" if detail else ""))
    if not cond: fails.append(name)

paper = open("paper.txt", encoding="utf-8").read()
paper_flat = " ".join(paper.split())

# The section map closes: ten numbered sections and the
# references, as the contents page heads them (checked on
# the whitespace-flattened text).
for head in ["1 Introduction",
             "2 Compact groups and the Borel-Weil theorem",
             "3 Examples for SL(2, R)",
             "4 Harish-Chandra modules and globalization",
             "5 Real parabolic induction and the globalization functors",
             "6 Examples of complex homogeneous spaces",
             "7 Dolbeault cohomology and maximal globalizations",
             "8 Compact supports and minimal globalizations",
             "9 Invariant bilinear forms and maps between representations",
             "10 Open questions",
             "References"]:
    check(f"contents head stands: {head[:44]}", head in paper_flat,
          f"count={paper_flat.count(head)}")

# The designed items, at their measured counts
check("'coholomogy' (Cor 8.14's statement) stands once",
      paper.count("coholomogy") == 1, f"count={paper.count('coholomogy')}")
check("'continous' (Thm 9.16(6)) stands once",
      paper.count("continous") == 1, f"count={paper.count('continous')}")
check("'The the space' (Cor 9.12) stands once",
      paper.count("The the space") == 1)
check("'Dolbealt' (after Cor 9.14) stands once",
      paper.count("Dolbealt") == 1)
check("'that it, a U -invariant vector' (Section 10) stands once",
      paper.count("that it, a U") == 1)
check("the minimal globalization is named '(the case g = ∞)' once, against Def 4.21's omega",
      paper.count("minimal globalization (the case g = ∞)") == 1)
check("'Casselman-Osborne' stands once (the author check's one 'sbor' substring)",
      paper.count("Casselman-Osborne") == 1)

# The bibliography: 24 alpha-keyed entries, each standing
# once, in the printed order
refs = paper[paper.rindex("References"):]
keys = ["Bou87", "Bra97", "Bra98", "Bru56", "BW80", "Cas89",
        "HC56", "Hel94", "How88", "How89", "Kna86", "Kos61",
        "KV95", "KZ77", "Sch85", "Ser55", "Ser59", "Tre67",
        "TW71", "Vog84", "Vog87", "Wei64", "Wol69", "Won99"]
found = re.findall(r"\[(Bou87|Bra97|Bra98|Bru56|BW80|Cas89|HC56|Hel94|How88|How89|Kna86|Kos61|KV95|KZ77|Sch85|Ser55|Ser59|Tre67|TW71|Vog84|Vog87|Wei64|Wol69|Won99)\]",
                   refs)
check("bibliography entries == 24, each once, in order", found == keys,
      f"found={len(found)}")

# The citing chain
c36 = open("citing036.txt", encoding="utf-8").read()
c36_flat = " ".join(c36.split())
check("Chapter 54's body spends [Vog08, Conjecture 10.3] once",
      c36_flat.count("canonical globalizations is discussed in") == 1)
check("Chapter 54's bibliography carries [Vog08]", "[Vog08]" in c36)
check("Paper 036's acknowledgements thank David Vogan (as the held citing text prints it)",
      "David Vogan" in c36_flat)
c84 = open("citing084.txt", encoding="utf-8").read()
check("Paper 084's bibliography carries the work as [19] in LNM form",
      "259-344, Lecture Notes in Math., 1931" in " ".join(c84.split()))

# Held-text identity numbers
import hashlib
pdf = open("paper.pdf", "rb").read()
check("paper.pdf is 506,558 bytes", len(pdf) == 506558, f"{len(pdf)}")
check("paper.pdf sha256 stands", hashlib.sha256(pdf).hexdigest().startswith("5ba68e39"))
txt = open("paper.txt", "rb").read()
check("paper.txt is 218,697 bytes", len(txt) == 218697, f"{len(txt)}")
check("paper.txt sha256 stands", hashlib.sha256(txt).hexdigest().startswith("39ee62df"))

# The queue record at rank 58
rows = [json.loads(l) for l in open("../network/queue.jsonl")]
check("queue rows == 624", len(rows) == 624)
r58 = rows[57]
check("rank 58 is the Vogan work record, still queued",
      r58.get("status") == "queued" and "vogan" in r58.get("key", ""),
      r58.get("key", "")[:60])

# Author-check standings in the tracker before this filing
trk = open("before.phext", encoding="utf-8").read()
check("'David A. Vogan' stands nowhere in the tracker before this filing",
      trk.count("David A. Vogan") == 0)
check("'David Vogan' stands nowhere as a contiguous string (wraps intervene)",
      trk.count("David Vogan") == 0)
check("'Vogan' stands nine times, all inside this work's citations",
      trk.count("Vogan") == 9, f"count={trk.count('Vogan')}")

print(f"\n{('ALL PASS' if not fails else 'FAILURES: ' + ', '.join(fails))}")
sys.exit(1 if fails else 0)
