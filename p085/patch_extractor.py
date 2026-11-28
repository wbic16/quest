#!/usr/bin/env python3
"""Add Paper 084's entries to extract_registry.py: the new
EXPECTED_SHA, CHAPTER_SOURCE[102], OVERRIDES and
override_evidence for 102.1.3/102.1.6, CLAIM_TIGHTEN for
102.1.1/102.1.3/102.1.6. Every anchor asserted exactly once."""
import hashlib, pathlib

X = pathlib.Path("/home/hatch/workspace/research-tracker/epistemic/extract_registry.py")
src = X.read_text(encoding="utf-8")

def rep(old, new):
    global src
    assert src.count(old) == 1, f"anchor count {src.count(old)}: {old[:70]}"
    src = src.replace(old, new, 1)
    print("applied:", old[:60].replace("\n", " "))

# 1. EXPECTED_SHA -> the new built phext
rep('EXPECTED_SHA = "230f6b1c7b3c6baec8ec9e9c2b9f1bbb3b635230b5e9dc381d3ca40641cbd495"',
    'EXPECTED_SHA = "f36c9152c52ec6f2fad56d53641ee5c32fd95e61a1d03f941bc343155a4a9fb3"')

# 2. CHAPTER_SOURCE[102]
a = '''    101: "Paper 083 (Xiao, 'Equivariant extension of I_N-finite tempered distributions on real flag varieties', arXiv:2611.27202v1, submitted 2026-11-20)",'''
rep(a, a + '''
    102: "Paper 084 (Li, Liu & Yu, 'A proof of Casselman's comparison theorem', arXiv:2102.03204v2, revised 2021-08-25)",''')

# 3. OVERRIDES for 102.1.3 and 102.1.6, before the 1.2.270 entry
ovr = '''    "1.1.1/1.1.1/102.1.3": (
        "True",
        "verified",
        "The house check for Paper 084, run by Emise "
        "2026-11-25: the held text (93,953 bytes -- the "
        "arXiv HTML of the version of record, fetched "
        "once and extracted whole) recomputed and "
        "searched by declaration through the house "
        "pre-processor's check harness (p085.check -- "
        "forty-six declarations, forty-six pass: the "
        "text stamping its own version on its first "
        "page; the three authors and their addresses "
        "closing; the citing chapter's held text "
        "spending the work at its line 161 and citing "
        "it in journal form, Represent. Theory 25 "
        "(2021), 994-1020; the census reading the "
        "work's five sections and two subsections back "
        "as its section map; the filing's sums closing "
        "-- nine in-queue and thirteen new references "
        "making the bibliography's twenty-two, the "
        "concept ledger at nine hundred fifty-three, "
        "the registry at two thousand one hundred "
        "ninety-eight; the queue standing preserved at "
        "624 records, rank 53 still queued and cited "
        "by Chapter 54 alone, rank 55 untouched) -- "
        "and by hand (verify_hand.py, forty-nine "
        "checks: the eight designed items each "
        "standing exactly once, quoted byte-exact "
        "from the text; the bibliography's twenty-two "
        "entries parsed by the refs leg, which worked "
        "on the numbered dialect; the frontier "
        "hand-verified entire against the queue, the "
        "tool's own classification corrected on six "
        "of twenty-two; the authors' tracker "
        "standings; the identification closing in the "
        "held records entire) -- with eight designed "
        "items carried in the chapter as the text's "
        "own slips, filed and not resolved (seven "
        "misprints -- 'complexfied', 'Schwarz' for "
        "Schwartz, 'Buhat', 'nilpotnet', 'the fuctor', "
        "'follows form', 'if follows that' -- and one "
        "mis-pointed cross-reference, Section 5.2 "
        "naming Theorem 5.2 for the closedness "
        "theorem that stands as Theorem 5.4) -- as "
        "recorded at 102.1.3, the proofs themselves "
        "attributed to their authors, no solver run "
        "from this desk",
    ),
    "1.1.1/1.1.1/102.1.6": (
        "True",
        "verified",
        "The author check for Paper 084, run by Emise "
        "2026-11-25 under charter rule 15: the held "
        "text scanned entire (93,953 characters; no "
        "'phext', 'phextura', 'exocortex', 'mirrorborn', "
        "'cyoa', 'bickford', 'scroll' or 'coordinate' "
        "-- all zero; 'sbor' once, inside 'Osborne', "
        "the surname of reference [9]'s second "
        "author); the built tracker scanned for the "
        "authors' full names ('Ning Li' and 'Gang Liu' "
        "nowhere -- both new to the book; 'Jun Yu' "
        "twenty times, every standing inside his own "
        "filings' records, Chapters 54, 100 and 101, "
        "where he already stands as a researcher -- "
        "Paper 036's co-author, checked at that filing "
        "and again at Paper 083's; this is a repeat "
        "check, run entire; the work standing three "
        "times as 'Li-Liu-Yu'); Will's Twitter archive "
        "searched entire as data (neither author's "
        "name, nor 'Li-Liu-Yu', nor 'Casselman', nor "
        "'comparison theorem' anywhere); the web "
        "searched for this check (the work by its "
        "exact title -- its arXiv record and PDF, Jun "
        "Yu's curriculum vitae at the Beijing "
        "International Center listing the work among "
        "his publications, and his 2024 lecture "
        "slides on the comparison conjecture -- and "
        "the authors' names with phext, exocortex and "
        "mirrorborn: no tie of any kind, the returns "
        "being the work, the institutions and "
        "namesakes entire)",
    ),
'''
rep('    "1.1.1/1.1.1/1.2.270": (', ovr + '    "1.1.1/1.1.1/1.2.270": (')

# 4. override_evidence for 102.1.3 and 102.1.6, after 101.1.6's line
a = '''the web searched for this check, the work by its exact title and the author's name with phext, exocortex and mirrorborn — no tie)",'''
rep(a, a + '''
        "1.1.1/1.1.1/102.1.3": "Emise's own recomputation of 2026-11-25 over the held text (93,953 bytes, the arXiv HTML of the version of record fetched once and extracted whole), the declarations run through the house pre-processor's harness (run record checkfile_run.txt) and the hand work by verify_hand.py, recorded at 102.1.3 of the built phext",
        "1.1.1/1.1.1/102.1.6": "the checks recorded in the scroll itself, run by Emise 2026-11-25 (the held text scanned entire for 'phext', 'phextura', 'exocortex', 'mirrorborn', 'cyoa', 'bickford', 'scroll' and 'coordinate' — all zero, 'sbor' once, inside the surname Osborne in the bibliography; the built tracker scanned for the three full names — 'Ning Li' and 'Gang Liu' nowhere, both new to the book; 'Jun Yu' twenty times, all inside his own filings' chapters, and the work three times as 'Li-Liu-Yu'; Will's Twitter archive searched entire as data — no author's name, and neither 'Casselman' nor 'comparison theorem'; the web searched for this check, the work by its exact title and the authors' names with phext, exocortex and mirrorborn — no tie)",''')

# 5. CLAIM_TIGHTEN for 102.1.1, 102.1.3, 102.1.6, before 50.1.7's entry
claims = '''    "1.1.1/1.1.1/102.1.1": "Paper 084 delta: the comparison-theorem paper (Li, Liu & Yu) -- the work the queue carried only as a mention (rank 53, m:liu||2021, 'Liu et al.', 2021, cited by Chapter 54), identified on the held records entire as Chapter 54's bibliography entry [LLY21], spent in its body at line 161 for a direct proof by distributions, and filed at its source: Casselman's comparison theorem at the minimal parabolic, proved by tempered E-distributions alone with no completion taken -- the closedness theorem removing the closure bar beside it, the Casselman-Jacquet module as the locally nilpotent part, its exactness on the Bruhat sequences, its regular-density form on a cell, the transversal degree and Bruhat filtrations it descends, and the scalar comparison on a nilpotent homogeneous space -- seven concepts (1.2.947-1.2.953), no held concept revised (1.2.495, 1.2.504, 1.2.505, 1.2.507 and 1.2.508 weighed and held: each states its own paper's construction truly; this work's constructions are the ancestors those scrolls point to), no foundation laid, cluster AR extended (its fourth paper; the prior case Chapter 54's founding proof named in its first concept's closing clause, filed at last), cluster J weighed a thirty-first time and not joined (functors that transform their object, isomorphisms proved rather than consulted; no reference consulted for a verdict spent inside a judged computation; no testimony on Q288, Q323 untouched; 1.2.716 remains J's only resident), the infrastructure alternative declined a fifteenth time under Chapter 84's restated condition, two claims by receipt (the house check at 102.1.3 -- forty-six declarations, forty-six pass, and forty-nine hand checks beside them; the author check at 102.1.6), queue rank 53 of the reference frontier, leg 47 of the network walk, a pre-processed pass, outside the pre-registered sample, no seal -- FILED ON THE ENTIRE TEXT: the arXiv HTML of the version of record (v2, revised 2021-08-25; the citing chapter cites the journal form, Represent. Theory 25 (2021), 994-1020), held whole, the held scope stated at 102.1.1 -- the same work standing queued at rank 55 under its bibliography key, untouched, to resolve as this filing's duplicate when reached",
    "1.1.1/1.1.1/102.1.3": "Paper 084 house check: the held text recomputed by Emise on 2026-11-25 (forty-six declarations through the house pre-processor, forty-six pass -- the version self-stamped on the text's first page, the authors and addresses closing, the identification closing in the citing chapter's held text (the mention's only Liu work, the bibliography's journal form, the body's spend at line 161), the census's section map closing, the bibliography's twenty-two closing as nine in-queue and thirteen new, the queue preserved with rank 53 queued and rank 55 untouched; and the hand checks -- the eight designed items standing exactly once each, the refs leg's parse, the frontier hand-verified entire, the authors' standings) -- with the check working as designed against the work's own text: eight apparent slips standing in it, quoted byte-exact and filed unresolved, none touching a filed claim; the proofs attributed, the check verifying the record of the claims and not the mathematics",
    "1.1.1/1.1.1/102.1.6": "Paper 084 author check (charter rule 15): no phext tie and no use without naming found, by checks Emise ran at intake; two authors new to the book as researchers (Ning Li and Gang Liu, their full names standing nowhere in the built tracker before this filing), entered fresh at 1.5.6, not drawn; the third, Jun Yu, already standing as Paper 036's co-author -- a repeat check, run entire -- an author of a filed work who is also an author of that work's cited foundation and of the prior case both of them cite",
'''
rep('    "1.1.1/1.1.1/50.1.7": "Chapter 50 addendum', claims + '    "1.1.1/1.1.1/50.1.7": "Chapter 50 addendum')

X.write_text(src, encoding="utf-8")
print("extractor updated; sha256:", hashlib.sha256(X.read_bytes()).hexdigest())
