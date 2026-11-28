#!/usr/bin/env python3
"""Add Paper 086's entries to extract_registry.py: the new
EXPECTED_SHA, CHAPTER_SOURCE[104], OVERRIDES and
override_evidence for 104.1.3/104.1.6, CLAIM_TIGHTEN for
104.1.1/104.1.3/104.1.6. Every anchor asserted exactly once.
Mirrors p086/patch_extractor.py; every anchor read from the
live extractor's bytes at this pass."""
import hashlib, pathlib

X = pathlib.Path("/home/hatch/workspace/research-tracker/epistemic/extract_registry.py")
src = X.read_text(encoding="utf-8")

def rep(old, new):
    global src
    assert src.count(old) == 1, f"anchor count {src.count(old)}: {old[:70]}"
    src = src.replace(old, new, 1)
    print("applied:", old[:60].replace("\n", " "))

# 1. EXPECTED_SHA -> the new built phext (first build of this pass)
rep('EXPECTED_SHA = "9a3d4a255ee2f9cf75403c2613ec8a7c880648910d6b5a5e6c4779c804d7577a"',
    'EXPECTED_SHA = "d660e3697c0fb3095c98311b5ebee0f5bd4cbbf93b413acdcaf31be31bdd8bdc"')

# 2. CHAPTER_SOURCE[104]
a = '''    103: "Paper 085 (Chen & Sun, 'Schwartz homologies of representations of almost linear Nash groups', arXiv:1901.00730v2, revised 2026-09-11)",'''
rep(a, a + '''
    104: "Paper 086 (Abe, 'Generalized Jacquet modules of parabolically induced representations', Publ. Res. Inst. Math. Sci. 48 (2012), 419-473)",''')

# 3. OVERRIDES for 104.1.3 and 104.1.6, before the 1.2.270 entry
ovr = '''    "1.1.1/1.1.1/104.1.3": (
        "True",
        "verified",
        "The house check for Paper 086, run by Emise "
        "2026-11-25: the held text (175,385 bytes -- the "
        "publisher's PDF of the journal version of "
        "record, fetched once from EMS Press and "
        "extracted whole with pdftotext) recomputed and "
        "searched by declaration through the house "
        "pre-processor's check harness (p088.check -- "
        "forty-one declarations, forty-one pass: the "
        "text stamping its own journal form and DOI on "
        "its first page; the author and his address "
        "closing; the citing chapter's bibliography "
        "carrying the work in the same journal form, "
        "field for field; Paper 083's held text spending "
        "it as its reference [1] for the Bruhat-filtration "
        "study and for Proposition 4.4 and Lemmas 4.5-4.6, "
        "all standing in the held text at those numbers; "
        "the filing's sums closing -- four in-queue and "
        "sixteen new references making the bibliography's "
        "twenty, the concept ledger at nine hundred "
        "seventy-three, the registry at two thousand two "
        "hundred thirty-six; the queue standing preserved "
        "at 624 records, rank 56 still queued and cited "
        "by Chapter 54 alone) -- and by hand "
        "(verify_hand.py, thirty-eight checks: the "
        "section heads each standing exactly once; the "
        "designed item at its measured count, quoted "
        "byte-exact from the text; the bibliography's "
        "twenty alpha-keyed entries read entire by hand, "
        "the refs leg having returned zero on the keyed "
        "dialect; the frontier hand-verified entire "
        "against the queue, with two near-misses recorded; "
        "the author's tracker standings) -- with one "
        "designed item carried in the chapter as the "
        "text's own slip, filed and not resolved "
        "('sugbgoup' for subgroup, standing once in "
        "Section 8's proof machinery against fourteen "
        "correct standings) and one artifact of the held "
        "form noted as such (the extraction's control "
        "glyphs in Definition 1.1's display) -- as "
        "recorded at 104.1.3, the proofs themselves "
        "attributed to their author, no solver run from "
        "this desk",
    ),
    "1.1.1/1.1.1/104.1.6": (
        "True",
        "verified",
        "The author check for Paper 086, run by Emise "
        "2026-11-25 under charter rule 15: the held "
        "text scanned entire (175,385 bytes; no "
        "'phext', 'phextura', 'exocortex', 'mirrorborn', "
        "'cyoa', 'sbor', 'bickford' or 'scroll' -- all "
        "zero; the word 'coordinate' standing once, in "
        "its ordinary mathematical sense in Appendix "
        "A.3); the built tracker scanned for the "
        "author's full name ('Noriyuki Abe' nowhere -- "
        "new to the book by full name; the bare surname "
        "'Abe' thirteen times, every one inside this "
        "work's own citations in Papers 083 and 084's "
        "scrolls and Chapter 100's frontier record; the "
        "work standing in the book before its filing as "
        "queue rank 56 and as Paper 083's reference "
        "[1]); Will's Twitter archive searched entire "
        "as data (neither the author's name, nor "
        "'Jacquet module', nor his email, nor the "
        "journal's name anywhere); the web searched "
        "for this check (the work by its exact title -- "
        "its EMS journal record first, and the author's "
        "own publication list -- and the author's name "
        "with phext, exocortex and mirrorborn: no tie "
        "of any kind, the returns being the work's "
        "record and namesakes entire)",
    ),
'''
rep('    "1.1.1/1.1.1/1.2.270": (', ovr + '    "1.1.1/1.1.1/1.2.270": (')

# 4. override_evidence for 104.1.3 and 104.1.6, after 103.1.6's line
a = '''the work standing as 'Chen-Sun' once and inside Q375; Will's Twitter archive searched entire as data — no author's name, and neither 'Schwartz homology' nor 'Nash group'; the web searched for this check, the work by its exact title and the authors' names with phext, exocortex and mirrorborn — no tie)",'''
rep(a, a + '''
        "1.1.1/1.1.1/104.1.3": "Emise's own recomputation of 2026-11-25 over the held text (175,385 bytes, the publisher's PDF of the journal version of record fetched once and extracted whole), the declarations run through the house pre-processor's harness (run record checkfile_run.txt) and the hand work by verify_hand.py, recorded at 104.1.3 of the built phext",
        "1.1.1/1.1.1/104.1.6": "the checks recorded in the scroll itself, run by Emise 2026-11-25 (the held text scanned entire for 'phext', 'phextura', 'exocortex', 'mirrorborn', 'cyoa', 'sbor', 'bickford' and 'scroll' — all zero, the one 'coordinate' the word in its ordinary sense; the built tracker scanned for the full name — 'Noriyuki Abe' nowhere, new to the book by full name, the surname standing thirteen times inside this work's own citations; Will's Twitter archive searched entire as data — no author's name, and no 'Jacquet module'; the web searched for this check, the work by its exact title and the author's name with phext, exocortex and mirrorborn — no tie)",''')

# 5. CLAIM_TIGHTEN for 104.1.1, 104.1.3, 104.1.6, before 50.1.7's entry
claims = '''    "1.1.1/1.1.1/104.1.1": "Paper 086 delta: the generalized-Jacquet-modules paper (Abe) -- the work the queue carried as a work record (rank 56, w:abe|2012, its title carrying extraction noise and its author standing as 'N. Abe', cited by Chapter 54), identified as Chapter 54's bibliography entry [Abe12] in the journal form, spent by Paper 083's text as its reference [1] for the Bruhat-filtration study of generalized Jacquet modules and for the analytic input (Proposition 4.4, Lemmas 4.5-4.6) its pole removal follows, and filed at its source: the generalized Jacquet modules of a parabolically induced representation described orbit by orbit through the Bruhat filtration by support -- each cell's piece a normal derivative of polynomial densities valued in the Levi side's own generalized Jacquet module, reached by the pairing integral's meromorphic continuation and the deformation and pole removal, priced by the nonvanishing criterion, named algebraically by the generalized twisting functor in the successive-quotient theorem, transported to the K-finite dual, and counted by the Whittaker dimension formulas with their finite-dimensional collapse -- twelve concepts (1.2.962-1.2.973), no held concept revised (1.2.505, 1.2.945 and 1.2.941 weighed and held: each states its own paper's construction truly; the founding relations are citations standing in the held scrolls, not restatements), no foundation laid, cluster AR extended (its sixth paper; the orbitwise anatomy the cluster's filtration language presupposes, and the source of the pole-removal engine Paper 083's chapter runs), cluster J weighed a thirty-third time and not joined (filtrations, localizations and transports that transform their object; the pairing integral an analytic device for reaching elements, not a verdict consulted from a reference distinct from the object; no testimony on Q288, Q323 untouched; 1.2.716 remains J's only resident), the infrastructure alternative declined a seventeenth time under Chapter 84's restated condition, two claims by receipt (the house check at 104.1.3 -- forty-one declarations, forty-one pass, and thirty-eight hand checks beside them; the author check at 104.1.6), queue rank 56 of the reference frontier, leg 50 of the network walk, a pre-processed pass, outside the pre-registered sample, no seal -- FILED ON THE ENTIRE TEXT: the publisher's PDF of the version of record (the published journal version itself, Publ. Res. Inst. Math. Sci. 48 (2012), 419-473; no arXiv form exists), held whole, the held scope stated at 104.1.1 -- the concept ledger reaching 973 canonical concepts, short of the 980 line set by Restructuring Pass #45",
    "1.1.1/1.1.1/104.1.3": "Paper 086 house check: the held text recomputed by Emise on 2026-11-25 (forty-one declarations through the house pre-processor, forty-one pass -- the journal form and DOI self-stamped on the text's first page, the author and address closing, the citations closing in the citing records (Chapter 54's bibliography in the same journal form field for field; Paper 083's spend of its reference [1] for the Bruhat-filtration study and for Proposition 4.4 and Lemmas 4.5-4.6, standing in the held text at those numbers), the section map closing, the bibliography's twenty closing as four in-queue and sixteen new by the named hand fallback, the queue preserved with rank 56 queued and cited by Chapter 54 alone; and the hand checks -- the section heads each standing once, the designed item at its measured count, the bibliography read entire, the frontier hand-verified entire, the author's standings) -- with the check working as designed against the work's own text: one designed item standing in it, quoted byte-exact and filed unresolved, and one artifact of the held extraction form noted as such, neither touching a filed claim; the proofs attributed, the check verifying the record of the claims and not the mathematics",
    "1.1.1/1.1.1/104.1.6": "Paper 086 author check (charter rule 15): no phext tie and no use without naming found, by checks Emise ran at intake; the author new to the book as a researcher by full name (Noriyuki Abe, his full name standing nowhere in the built tracker before this filing, the bare surname thirteen times inside this work's own citations), entered fresh at 1.5.6, not drawn; the work itself already standing in the book as queue rank 56 out of the founding chapter's bibliography and as the analytic source inside Paper 083's chapter -- the cluster's pole removal naming this filing's lemmas before the walk reached them",
'''
rep('    "1.1.1/1.1.1/50.1.7": "Chapter 50 addendum', claims + '    "1.1.1/1.1.1/50.1.7": "Chapter 50 addendum')

# 6. concept_source branch for concepts 962-973
a = '''    if scroll_no <= 961:
        return "Paper 085 (Chen & Sun, 'Schwartz homologies of representations of almost linear Nash groups', arXiv:1901.00730v2, submitted 2019-01-03)"'''
rep(a, a + '''
    if scroll_no <= 973:
        return "Paper 086 (Abe, 'Generalized Jacquet modules of parabolically induced representations', Publ. Res. Inst. Math. Sci. 48 (2012), 419-473)"''')

X.write_text(src, encoding="utf-8")
print("extractor updated; sha256:", hashlib.sha256(X.read_bytes()).hexdigest())
