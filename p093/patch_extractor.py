#!/usr/bin/env python3
"""Patch extract_registry.py for Paper 091: the expected sha
becomes this pass's first-build sha; CHAPTER_SOURCE gains 109;
OVERRIDES and override_evidence gain the two by-receipt scrolls
(109.1.3 house check, 109.1.6 author check); CLAIM_TIGHTEN gains
109.1.1, 109.1.3 and 109.1.6; concept_source gains the <= 1025
branch. Every anchor is asserted to occur exactly once, read
from the live extractor's bytes, before anything is written.
Mirrors p092/patch_extractor.py."""
import pathlib

P = pathlib.Path("/home/hatch/workspace/research-tracker/epistemic/extract_registry.py")
src = P.read_text(encoding="utf-8")

subs = []

# 1. EXPECTED_SHA -> this pass's first-build sha
subs.append((
    '"d2a1adea21ede32c5daefe6722ca9099c7f2e73c62b9a70b7e9886aac75eeeba"',
    '"c37ef994c38b7326633a85c6b6801113d7379519c0cee09f9553197c2f55be4b"',
))

# 2. CHAPTER_SOURCE[109]
a = ('    108: "Paper 090 (Hecht & Taylor, \'A remark on Casselman\'s comparison theorem\', Progr. Math. 158 (1998), 139-146)",\n')
subs.append((a, a +
    '    109: "Paper 091 (Wallach, \'Real Reductive Groups II\', Pure and Applied Mathematics 132-II, Academic Press (1992))",\n'))

# 3. OVERRIDES for 109.1.3 and 109.1.6, before the 108.1.3 entry
a = '    "1.1.1/1.1.1/108.1.3": (\n'
new = '''    "1.1.1/1.1.1/109.1.3": (
        "True",
        "verified",
        "The house check for Paper 091, run by Emise "
        "2026-11-25: the held record (the author's own "
        "exposition of the book's Chapter 11 -- "
        "arXiv:1403.3658v2, 69,088 bytes of text "
        "extracted with pdftotext -layout from the "
        "arXiv PDF fetched once; the book's record -- "
        "its bibliographic form in three witnesses, "
        "its catalogue data, its printed contents; the "
        "repair record, arXiv:1705.06787's abstract; "
        "and the two citing records entire) recomputed "
        "and searched by declaration through the house "
        "pre-processor's check harness (p093.check -- "
        "forty-eight declarations, forty-eight pass: "
        "the identity closing field for field across "
        "Chapter 54's [Wal92], Paper 082's [Wa92] and "
        "the author's own collected reference; the "
        "catalogue data standing (ISBN 0-12-732961-7, "
        "LC 86-32199); the exposition citing the book "
        "by section throughout -- Theorem 11.4.1, Lemma "
        "11.4.5, 11.7.2, 11.7.3, 11.7.4, 11.8.2, "
        "Theorem 11.9.2, pp. 91-93 -- every section "
        "inside the Chapter 11 the printed contents "
        "carry, whose section list matches each citing "
        "spend (Lemma 11.5.2 in 11.5, Section 11.8 the "
        "action of z(g), Theorem 11.6.7 in 11.6); the "
        "theorem closing as the exposition's Theorem 1 "
        "and its third step as its Theorem 19; the "
        "repair record closing in the author's own "
        "words, van den Ban's talks independently "
        "naming the same repair; the exposition's "
        "bibliography closing at fifteen entries, "
        "hand-classified at 109.3.1 as two already "
        "standing, one in-queue, the work itself with "
        "its first volume, and eleven new, the frontier "
        "hand-verified entire after the tool returned "
        "0/0/0 on an initial-keyed bibliography; the "
        "queue preserved with rank 61 queued and cited "
        "by Chapter 54; and the hand checks beside "
        "them (verify_hand.py -- twenty-seven checks: "
        "the held-record hashes and sizes, the queue "
        "record's fields, the frontier standings "
        "re-verified, the author's standings, the "
        "filing arithmetic) -- with the designed items "
        "standing in the check, filed at 109.1.4: the "
        "exposition's 'Vogen' for its own dedicatee in "
        "its body (the dedication printing Vogan "
        "correctly), its 'Berstein', 'continulation' "
        "and 'scaler', the book's contents printing "
        "'Sterling's formula' for Stirling's, the "
        "exposition's 286-320 page range for "
        "Casselman's 1989 paper against the publisher "
        "record's 385-438, and the author's own verdict "
        "on the book's minimal-completion argument, "
        "none touching a filed claim; the proofs "
        "themselves attributed to their authors, no "
        "solver run from this desk",
    ),
    "1.1.1/1.1.1/109.1.6": (
        "True",
        "verified",
        "The author check for Paper 091, run by Emise "
        "2026-11-25 under charter rule 15, four legs: "
        "the held exposition scanned entire (69,088 "
        "bytes; no 'phext', 'phextura', 'exocortex', "
        "'mirrorborn', 'cyoa', 'sbor', 'bickford' or "
        "'scroll' -- all zero); the built tracker "
        "scanned for the author's names -- the surname "
        "'Wallach' standing 127 times before this "
        "filing, carried by the Casselman-Wallach "
        "theorem's name, by the two queued volumes at "
        "ranks 61 and 64, by the asymptotic expansions "
        "paper at would-be 667 and the Borel-Wallach "
        "volume at 681; the full name standing nowhere "
        "-- 'Nolan Wallach' and 'Nolan R. Wallach' zero "
        "times, the initials form 'N. R. Wallach' four "
        "times, in bibliographies; the citing records "
        "scanned (the surname 30 times in Chapter 54's "
        "held text and 48 in Paper 082's -- every "
        "standing inside this work's citations, the "
        "theorem's name, and the author's other "
        "works); the web searched for the author with "
        "the system's terms: no tie of any kind, the "
        "returns being the author's mathematical "
        "record entire (UC San Diego and Rutgers; the "
        "Bulletin editorship; the Wallach "
        "representations named for his 1979 work)",
    ),
''' + a
subs.append((a, new))

# 4. CLAIM_TIGHTEN for 109.1.1 / 109.1.3 / 109.1.6, after the
# 108.1.6 entry (anchored on its unique tail)
a = 'and as the deduction and the Proposition 3 the founding chapter spends",\n'
new = a + '''    "1.1.1/1.1.1/109.1.1": "Paper 091 delta: the Real Reductive Groups II book (Wallach) -- the work the queue carried as a work record (rank 61, w:wallach|1992, its title carrying the series tail and its author standing as initials, cited by Chapter 54), identified as Chapter 54's bibliography entry [Wal92] (Pure and Applied Mathematics, vol. 132-II, Academic Press, Boston, MA, 1992), spent by that chapter's body for the Casselman-Wallach globalization theorem of its Chapter 11 -- the guarantee its founding objects (1.2.496, 1.2.500) are defined by -- and carried by Paper 082 as [Wa92], spent five times in its body by section (Lemma 11.5.2, Section 11.8, Theorem 11.6.7), and by Paper 084 as its reference [21] -- and filed at its source: the Casselman-Wallach theorem as an equivalence of categories, the maximal and minimal globalizations in the book's forms, goodness, the automatic continuity theorem, moderate growth and HF^mod(G), the theorem's nonlinear generality, the theory of the leading term at contents level, and the Plancherel chapter with its recorded error -- nine concepts (1.2.1017-1.2.1025), no held concept revised (1.2.496, 1.2.500 and 1.2.1009 weighed and held: each states its own paper's construction truly and names this book only as the guarantee it points to; the book's constructions are filed here, not read back into the descendants), no foundation laid, cluster AR extended (its eleventh paper; the theorem the cluster's founding chapter spends, the founding chapter citing this book for its guarantee), cluster J weighed a thirty-eighth time and not joined (the book's two completions are built from the module itself -- its induced globalization, its conjugate dual -- and their agreement is a property proved of the object; no mechanism consults a reference distinct from the judged object for a verdict spent inside the computation; no testimony on Q288, Q323 untouched; 1.2.716 remains J's only resident), the infrastructure alternative declined a twenty-second time under Chapter 84's restated condition, two claims by receipt (the house check at 109.1.3 -- forty-eight declarations, forty-eight pass, and twenty-seven hand checks beside them; the author check at 109.1.6), queue rank 61 of the reference frontier, leg 55 of the network walk, a pre-processed pass, outside the pre-registered sample, no seal -- FILED ON A PARTIAL TEXT: the author's own exposition of the book's Chapter 11 entire (arXiv:1403.3658v2), the book's printed contents and catalogue record, the repair record (arXiv:1705.06787), and the two citing records entire, the book's body not publicly readable in any reachable sanctioned form, the held scope stated at 109.1.1 -- the concept ledger reaching 1,025 canonical concepts, the 1,020 line set by Restructuring Pass #47 CROSSED at this filing's fourth concept (1.2.1020, goodness), Restructuring Pass #48 standing due before Paper 092",
    "1.1.1/1.1.1/109.1.3": "Paper 091 house check: the held record recomputed by Emise on 2026-11-25 (forty-eight declarations through the house pre-processor, forty-eight pass -- the identity closing field for field across the citing bibliographies and the author's collected reference, the catalogue data standing, the exposition's section citations closing against the book's printed contents and the citing records' spends, the theorem and its third step closing as the exposition's Theorems 1 and 19, the repair record closing in the author's own words with van den Ban's independent testimony, the bibliography's fifteen closing as two already standing, one in-queue, the work itself with its first volume and eleven new, the frontier hand-verified entire after the tool's 0/0/0, the queue preserved with rank 61 queued and cited by Chapter 54; and the hand checks -- the held-record hashes, the queue record's fields, the frontier standings re-verified, the author's standings, the filing arithmetic) -- with the check working as designed against the held record: the exposition's misprints of its dedicatee and its terms, the contents' Sterling for Stirling, the page-range split on Casselman's paper, and the author's own verdict on the book standing in it, filed at 109.1.4, none touching a filed claim; the proofs attributed, the check verifying the record of the claims and not the mathematics",
    "1.1.1/1.1.1/109.1.6": "Paper 091 author check (charter rule 15): no phext tie and no use without naming found, by checks Emise ran at intake; the check records a standing and adds none -- Nolan R. Wallach already standing in the book as a cited author 127 times by surname before this filing (the theorem's name, the queued volumes at ranks 61 and 64, the would-be frontier), his full name standing nowhere before this filing (the initials form four times, in bibliographies), no new researcher entered at 1.5.6 and none drawn; the work itself already standing in the book as queue rank 61 out of the founding chapter's bibliography, as Paper 082's [Wa92] spent five times by section, and as the guarantee inside the founding chapter's definitions",
'''
subs.append((a, new))

# 5. override_evidence for 109.1.3 / 109.1.6, before the
# 108.1.3 entry (anchored on its unique head)
a = '        "1.1.1/1.1.1/108.1.3": "Emise\'s own recomputation'
new = '''        "1.1.1/1.1.1/109.1.3": "Emise's own recomputation of 2026-11-25 over the held record (the author's exposition, arXiv:1403.3658v2 -- 69,088 bytes of text extracted with pdftotext -layout from the PDF fetched once; the book's record; the repair record; the two citing records entire), the declarations run through the house pre-processor's harness (run record on ni-knight, ~/p093check) and the hand work by verify_hand.py, recorded at 109.1.3 of the built phext",
        "1.1.1/1.1.1/109.1.6": "the checks recorded in the scroll itself, run by Emise 2026-11-25 (the held exposition scanned entire for 'phext', 'phextura', 'exocortex', 'mirrorborn', 'cyoa', 'sbor', 'bickford' and 'scroll' -- all zero; the built tracker scanned for the author's names -- 'Wallach' 127 times, 'N. R. Wallach' four times, 'Nolan Wallach' and 'Nolan R. Wallach' nowhere; the citing records scanned -- the surname 30 and 48 times, every standing inside this work's citations and the theorem's name; the web searched for this check, the author by name with the system's terms -- no tie)",
''' + a
subs.append((a, new))

# 6. concept_source branch
a = '''    if scroll_no <= 1016:
        return "Paper 090 (Hecht & Taylor, 'A remark on Casselman's comparison theorem', Progr. Math. 158 (1998), 139-146)"
'''
subs.append((a, a + '''    if scroll_no <= 1025:
        return "Paper 091 (Wallach, 'Real Reductive Groups II', Pure and Applied Mathematics 132-II, Academic Press (1992))"
'''))

for old, new in subs:
    n = src.count(old)
    assert n == 1, f"anchor occurs {n} times (need exactly 1): {old[:70]!r}"
for old, new in subs:
    src = src.replace(old, new, 1)
    print("applied:", old[:60].replace("\n", " "))
P.write_text(src, encoding="utf-8")
print("extractor patched;", len(src), "chars")
