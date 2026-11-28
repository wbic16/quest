#!/usr/bin/env python3
"""Hand checks for Paper 089 (Casselman-Hecht-Milicic
2000), complementing p091.check."""
import hashlib, json, re, sys
fails = []
def check(name, cond, detail=""):
    print(("PASS " if cond else "FAIL ") + name + (f" — {detail}" if detail else ""))
    if not cond: fails.append(name)

paper = open("paper.txt", encoding="utf-8").read()
paper_flat = " ".join(paper.split())

# The section map closes: nine numbered sections, two
# appendices and the references, as the contents page
# heads them (checked on the whitespace-flattened text).
for head in ["1. Introduction",
             "2. Schwartz spaces and tempered distributions",
             "3. Filtrations attached to a stratification",
             "4. Bruhat filtration",
             "5. Lie algebra homology of the twisted regular representation on the Schwartz space",
             "6. Whittaker vectors for smooth principal series",
             "7. Holomorphic continuation of Jacquet integrals",
             "8. The Whittaker functor",
             "9. Linear quasisplit groups",
             "Appendix A. Some results on nuclear spaces",
             "Appendix B. Holomorphic vector valued functions",
             "References"]:
    check(f"contents head stands: {head[:44]}", head in paper_flat,
          f"count={paper_flat.count(head)}")

# The designed items, at their measured counts
check("'define define' (Section 1.1, ligature form) stands once",
      paper.count("deﬁne deﬁne") == 1, f"count={paper.count('deﬁne deﬁne')}")
check("'which as so far been' (Introduction) stands once",
      paper.count("which as so far been") == 1)
check("'a a local property' (Section 2) stands once",
      paper.count("a a local property") == 1)
check("'In the eight section' (Section 1.5) stands once",
      paper.count("In the eight section") == 1)
check("the (Gr C^infty(E))' formula prints (X) for (E) twice (Section 3)",
      paper.count("(Fp+1 C ∞ (X))⊥ /(Fp C ∞ (X))⊥") == 1)
check("'psi-covartiant' (Section 7) stands once, against 'psi-covariant' in the same passage",
      paper.count("covartiant") == 1 and paper.count("covariant") >= 2)
check("'T a strict morphism if and only if' (Appendix A) stands once",
      paper.count("T a strict morphism if and only if") == 1)
check("'im T is closed in W' (Appendix A, proof of A.1) stands once",
      paper.count("closed in W") == 1)

# The dedication stands
check("the work is dedicated to Harish-Chandra's memory",
      "dedicate this paper to his memory" in paper_flat)

# The bibliography: 30 numbered entries, in the printed
# order, read by their first authors' names — searched
# on the flattened text with combining accents stripped
# and NBSPs normalized (the extraction's own forms).
import unicodedata
def norm(s):
    s = unicodedata.normalize("NFD", s)
    s = "".join(ch for ch in s if unicodedata.category(ch) != "Mn")
    return " ".join(s.replace("\xa0", " ").split())
refs = norm(paper)[norm(paper).rindex("References"):]
order = ["Armand Borel", "Nicolas Bourbaki", "Groupes et",
         "Espaces vectoriels topologiques", "Bozicevic",
         "Francois Bruhat", "Henri Cartan", "Letter to Harish-Chandra",
         "Canonical extensions", "Asymptotic behavior of matrix coefficients",
         "unramified principal series", "Du Cloux",
         "espaces (F) et (DF)", "Produits tensoriels",
         "constant term", "Maass-Selberg", "Whittaker integral",
         "Fonctions de Whittaker", "Automorphic forms on GL(2)",
         "Riemann-Hilbert", "Bertram Kostant", "Matumoto",
         "Helmut Schaefer", "Theorie des distributions",
         "multiplicity one theorem", "Tze-Ming To",
         "Van den Dries", "Asymptotic expansions of generalized matrix entries",
         "Lie algebra cohomology and holomorphic continuation",
         "Garth Warner"]
pos = [refs.find(s) for s in order]
check("bibliography entries == 30, each found, in order",
      all(p >= 0 for p in pos) and pos == sorted(pos),
      f"missing={[order[i] for i,p in enumerate(pos) if p<0]}")

# The citing chain
c36 = norm(open("citing036.txt", encoding="utf-8").read())
check("Chapter 54's bibliography carries [CHM00] in the proceedings form",
      "Proc. Sympos. Pure Math., vol. 68" in c36 and "151-190" in c36.replace("–", "-"))
check("Chapter 54's body spends [CHM00] twice (the proof build and Section 2)",
      c36.count("[ CHM00 ]") + c36.count("[ CHM00 ,") >= 2,
      f"build={c36.count('building on [ CHM00 ]')}, sec2={c36.count('[ CHM00 , Section 2]')}")
c83 = open("citing083.txt", encoding="utf-8").read()
check("Paper 083's introduction spends the work in one sentence, as [8]",
      "developed the Bruhat filtration for Schwartz sections" in c83)
check("Paper 083's bibliography carries the work as [8]",
      "Bruhat filtrations and Whittaker vectors for real groups" in c83)
p86 = open("../p088/paper.txt", encoding="utf-8").read()
check("Paper 086's text spends [CHM00, Theorem 5.12] (Remark 3.8)",
      "[CHM00, Theorem 5.12]" in p86)
check("Paper 086's text spends [CHM00] for the Bruhat filtration itself",
      "Bruhat filtration [CHM00]" in p86)

# Held-text identity numbers
pdf = open("paper.pdf", "rb").read()
check("paper.pdf is 430,023 bytes", len(pdf) == 430023, f"{len(pdf)}")
check("paper.pdf sha256 stands", hashlib.sha256(pdf).hexdigest().startswith("0dc32b8b"))
txt = open("paper.txt", "rb").read()
check("paper.txt is 139,805 bytes", len(txt) == 139805, f"{len(txt)}")
check("paper.txt sha256 stands", hashlib.sha256(txt).hexdigest().startswith("aceebf16"))

# The queue record at rank 59
rows = [json.loads(l) for l in open("../network/queue.jsonl")]
check("queue rows == 624", len(rows) == 624)
r59 = rows[58]
check("rank 59 is the CHM work record, still queued",
      r59.get("status") == "queued" and "casselman" in r59.get("key", ""),
      r59.get("key", "")[:60])

# Author-check standings in the tracker before this filing
trk = open("before.phext", encoding="utf-8").read()
check("'William Casselman' stands nowhere in the tracker before this filing",
      trk.count("William Casselman") == 0)
check("'Henryk Hecht' stands nowhere", trk.count("Henryk Hecht") == 0)
check("'Dragan Milicic' stands nowhere in either spelling",
      trk.count("Dragan Milicic") == 0 and trk.count("Dragan Miličić") == 0)
check("'Casselman' stands 250 times, all inside the cluster's citations and concept names",
      trk.count("Casselman") == 250, f"count={trk.count('Casselman')}")
check("'Hecht' stands 32 times", trk.count("Hecht") == 32,
      f"count={trk.count('Hecht')}")
check("the Milicic surname stands 15 times across its two spellings",
      trk.count("Milicic") + trk.count("Miličić") == 15,
      f"count={trk.count('Milicic') + trk.count('Miličić')}")

print(f"\n{('ALL PASS' if not fails else 'FAILURES: ' + ', '.join(fails))}")
sys.exit(1 if fails else 0)
