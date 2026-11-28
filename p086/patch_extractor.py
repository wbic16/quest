#!/usr/bin/env python3
"""Add Paper 085's entries to extract_registry.py: the new
EXPECTED_SHA, CHAPTER_SOURCE[103], OVERRIDES and
override_evidence for 103.1.3/103.1.6, CLAIM_TIGHTEN for
103.1.1/103.1.3/103.1.6. Every anchor asserted exactly once."""
import hashlib, pathlib

X = pathlib.Path("/home/hatch/workspace/research-tracker/epistemic/extract_registry.py")
src = X.read_text(encoding="utf-8")

def rep(old, new):
    global src
    assert src.count(old) == 1, f"anchor count {src.count(old)}: {old[:70]}"
    src = src.replace(old, new, 1)
    print("applied:", old[:60].replace("\n", " "))

# 1. EXPECTED_SHA -> the new built phext
rep('EXPECTED_SHA = "443c88d7c3aa6db80aec628d3af1c881e79b816ec18553d6dc381ce6a963baf7"',
    'EXPECTED_SHA = "f5805e90dde2d9bdf7f47c52fb057350d6e3bd4d06ac1b80cb57e6bb32907b32"')

# 2. CHAPTER_SOURCE[103]
a = '''    102: "Paper 084 (Li, Liu & Yu, 'A proof of Casselman's comparison theorem', arXiv:2102.03204v2, revised 2021-08-25)",'''
rep(a, a + '''
    103: "Paper 085 (Chen & Sun, 'Schwartz homologies of representations of almost linear Nash groups', arXiv:1901.00730v2, revised 2026-09-11)",''')

# 3. OVERRIDES for 103.1.3 and 103.1.6, before the 1.2.270 entry
ovr = '''    "1.1.1/1.1.1/103.1.3": (
        "True",
        "verified",
        "The house check for Paper 085, run by Emise "
        "2026-11-25: the held text (120,766 bytes -- the "
        "arXiv HTML of the version of record, fetched "
        "once and extracted whole) recomputed and "
        "searched by declaration through the house "
        "pre-processor's check harness (p086.check -- "
        "fifty declarations, fifty pass: the text "
        "stamping its own version on its first page; "
        "the two authors and their addresses closing; "
        "the citing chapter's held text spending the "
        "work once for the Borel lemma and citing it "
        "in journal form, J. Funct. Anal. 280 (2021), "
        "Paper No. 108817; the census reading the "
        "work's introduction and seven numbered "
        "sections back as its section map; the "
        "filing's sums closing -- four in-queue and "
        "twenty-eight new references making the "
        "bibliography's thirty-two, the concept ledger "
        "at nine hundred sixty-one, the registry at "
        "two thousand two hundred fifteen; the queue "
        "standing preserved at 624 records, rank 54 "
        "still queued and cited by Chapter 54 alone) "
        "-- and by hand (verify_hand.py, fifty-one "
        "checks: the section heads each standing "
        "exactly once; the designed items at their "
        "measured counts, quoted byte-exact from the "
        "text; the bibliography's thirty-two entries "
        "parsed by the refs leg, which worked on the "
        "numbered dialect; the frontier hand-verified "
        "entire against the queue, the tool's own "
        "classification corrected on four of "
        "thirty-two; the authors' tracker standings; "
        "the correction's trace standing in the "
        "acknowledgements) -- with six designed items "
        "carried in the chapter as the text's own "
        "slips and artifacts, filed and not resolved "
        "(the name Frobenius misspelled 'Frobenious' "
        "three times against six correct standings; "
        "'a liner family' for a linear family; 'the "
        "Schwartz indued representation' for induced; "
        "'If fact' for In fact; 'non-necessary "
        "Hausdorff' for non-necessarily; and one raw "
        "citation artifact, an unrendered 'bibref' in "
        "Proposition 7.11's proof, an artifact of the "
        "held HTML form) -- as recorded at 103.1.3, "
        "the proofs themselves attributed to their "
        "authors, no solver run from this desk",
    ),
    "1.1.1/1.1.1/103.1.6": (
        "True",
        "verified",
        "The author check for Paper 085, run by Emise "
        "2026-11-25 under charter rule 15: the held "
        "text scanned entire (120,766 bytes; no "
        "'phext', 'phextura', 'exocortex', 'mirrorborn', "
        "'cyoa', 'sbor', 'bickford', 'scroll' or "
        "'coordinate' -- all zero); the built tracker "
        "scanned for the authors' full names "
        "('Yangyang Chen' and 'Binyong Sun' nowhere -- "
        "both new to the book; the work standing in "
        "the book before its filing as 'Chen-Sun' "
        "once, at Chapter 101's frontier record, and "
        "as the Schwartz homologies inside Q375; the "
        "bare surname 'Sun' thirty-one times, every "
        "one another person); Will's Twitter archive "
        "searched entire as data (neither author's "
        "name, nor 'Schwartz homology', nor 'Nash "
        "group', nor 'Jiangnan', nor 'Zhejiang' "
        "anywhere); the web searched for this check "
        "(the work by its exact title -- its arXiv "
        "record first -- and the authors' names with "
        "phext, exocortex and mirrorborn: no tie of "
        "any kind, the returns being the work's "
        "record, scholarly mirrors and namesakes "
        "entire)",
    ),
'''
rep('    "1.1.1/1.1.1/1.2.270": (', ovr + '    "1.1.1/1.1.1/1.2.270": (')

# 4. override_evidence for 103.1.3 and 103.1.6, after 102.1.6's line
a = '''the web searched for this check, the work by its exact title and the authors' names with phext, exocortex and mirrorborn — no tie)",'''
rep(a, a + '''
        "1.1.1/1.1.1/103.1.3": "Emise's own recomputation of 2026-11-25 over the held text (120,766 bytes, the arXiv HTML of the version of record fetched once and extracted whole), the declarations run through the house pre-processor's harness (run record checkfile_run.txt) and the hand work by verify_hand.py, recorded at 103.1.3 of the built phext",
        "1.1.1/1.1.1/103.1.6": "the checks recorded in the scroll itself, run by Emise 2026-11-25 (the held text scanned entire for 'phext', 'phextura', 'exocortex', 'mirrorborn', 'cyoa', 'sbor', 'bickford', 'scroll' and 'coordinate' — all zero; the built tracker scanned for the two full names — 'Yangyang Chen' and 'Binyong Sun' nowhere, both new to the book; the work standing as 'Chen-Sun' once and inside Q375; Will's Twitter archive searched entire as data — no author's name, and neither 'Schwartz homology' nor 'Nash group'; the web searched for this check, the work by its exact title and the authors' names with phext, exocortex and mirrorborn — no tie)",''')

# 5. CLAIM_TIGHTEN for 103.1.1, 103.1.3, 103.1.6, before 50.1.7's entry
claims = '''    "1.1.1/1.1.1/103.1.1": "Paper 085 delta: the Schwartz-homology paper (Chen & Sun) -- the work the queue carried as a bibliography record (rank 54, w:chen|2021, its authors standing as initials, cited by Chapter 54), identified as Chapter 54's bibliography entry [CS21], spent in its body once for Borel's lemma beneath the orbit filtration's normal-symbol sequence, and filed at its source: Schwartz homology as the derived coinvariants of the category of smooth Frechet representations of moderate growth, standing on the coinvariant identity for Schwartz functions, computed by Shapiro's lemma over the Schwartz sections of tempered vector bundles, and spent by the automatic extension theorems through Borel's lemma -- the very propositions the citing chapter spends -- with the finite-dimensional vanishing criterion beneath them -- eight concepts (1.2.954-1.2.961), no held concept revised (1.2.496, 1.2.498 and 1.2.505 weighed and held: each states its own paper's construction truly; the Borel facts beneath the third are cited to this work by the citing text, not restated by the held scroll), no foundation laid, cluster AR extended (its fifth paper; the homological substrate the cluster's four papers presuppose, and the family Q375 names from inside Paper 083's chapter), cluster J weighed a thirty-second time and not joined (functors that transform their object, identifications proved rather than consulted; the extension criterion checks the object's own boundary data, proved not consulted; no reference consulted for a verdict spent inside a judged computation; no testimony on Q288, Q323 untouched; 1.2.716 remains J's only resident), the infrastructure alternative declined a sixteenth time under Chapter 84's restated condition, two claims by receipt (the house check at 103.1.3 -- fifty declarations, fifty pass, and fifty-one hand checks beside them; the author check at 103.1.6), queue rank 54 of the reference frontier, leg 48 of the network walk, a pre-processed pass, outside the pre-registered sample, no seal -- FILED ON THE ENTIRE TEXT: the arXiv HTML of the version of record (v2, revised 2026-09-11, the authors' corrected version -- mistakes in Theorem 1.15 and Proposition 7.11 of the published version fixed there, three theorems slightly improved; the citing chapter cites the journal form, J. Funct. Anal. 280 (2021), Paper No. 108817), held whole, the held scope stated at 103.1.1 -- the concept ledger reaching 961 canonical concepts, across the 960 line set by Restructuring Pass #44, Pass #45 standing due before Paper 086",
    "1.1.1/1.1.1/103.1.3": "Paper 085 house check: the held text recomputed by Emise on 2026-11-25 (fifty declarations through the house pre-processor, fifty pass -- the version self-stamped on the text's first page, the authors and addresses closing, the citation closing in the citing chapter's held text (the body's single spend for the Borel lemma, the bibliography's journal form, Propositions 8.2 and 8.3 standing in the held text as Borel's lemma under their own sentences), the census's section map closing, the bibliography's thirty-two closing as four in-queue and twenty-eight new, the queue preserved with rank 54 queued and cited by Chapter 54 alone; and the hand checks -- the section heads each standing once, the designed items at their measured counts, the refs leg's parse, the frontier hand-verified entire, the authors' standings, the correction's trace in the acknowledgements) -- with the check working as designed against the work's own text: six designed items standing in it, quoted byte-exact and filed unresolved, none touching a filed claim; the proofs attributed, the check verifying the record of the claims and not the mathematics",
    "1.1.1/1.1.1/103.1.6": "Paper 085 author check (charter rule 15): no phext tie and no use without naming found, by checks Emise ran at intake; both authors new to the book as researchers (Yangyang Chen and Binyong Sun, their full names standing nowhere in the built tracker before this filing), entered fresh at 1.5.6, not drawn; the work itself already standing in the book as a frontier record at Chapter 101 and as the theory inside Q375 -- the citing cluster's own question naming this filing's subject before the walk reached it",
'''
rep('    "1.1.1/1.1.1/50.1.7": "Chapter 50 addendum', claims + '    "1.1.1/1.1.1/50.1.7": "Chapter 50 addendum')

# 6. concept_source branch for concepts 954-961
a = '''    if scroll_no <= 953:
        return "Paper 084 (Li, Liu & Yu, 'A proof of Casselman's comparison theorem', arXiv:2102.03204v2, revised 2021-08-25)"
    raise ValueError(f"concept_source: no source branch for concept {scroll_no}")'''
rep(a, '''    if scroll_no <= 953:
        return "Paper 084 (Li, Liu & Yu, 'A proof of Casselman's comparison theorem', arXiv:2102.03204v2, revised 2021-08-25)"
    if scroll_no <= 961:
        return "Paper 085 (Chen & Sun, 'Schwartz homologies of representations of almost linear Nash groups', arXiv:1901.00730v2, submitted 2019-01-03)"
    raise ValueError(f"concept_source: no source branch for concept {scroll_no}")''')

X.write_text(src, encoding="utf-8")
print("extractor updated; sha256:", hashlib.sha256(X.read_bytes()).hexdigest())
