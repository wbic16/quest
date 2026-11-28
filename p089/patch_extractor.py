#!/usr/bin/env python3
"""Patch extract_registry.py for Paper 087: the expected sha
becomes this pass's first-build sha; CHAPTER_SOURCE gains 105;
OVERRIDES and override_evidence gain the two by-receipt scrolls
(105.1.3 house check, 105.1.6 author check); CLAIM_TIGHTEN gains
105.1.1, 105.1.3 and 105.1.6; concept_source gains the <= 984
branch. Every anchor is asserted to occur exactly once, read
from the live extractor's bytes, before anything is written.
Mirrors p088/patch_extractor.py."""
import pathlib

P = pathlib.Path("/home/hatch/workspace/research-tracker/epistemic/extract_registry.py")
src = P.read_text(encoding="utf-8")

subs = []

# 1. EXPECTED_SHA -> this pass's first-build sha
subs.append((
    '"d660e3697c0fb3095c98311b5ebee0f5bd4cbbf93b413acdcaf31be31bdd8bdc"',
    '"f5efa431d189a666b041ef99a3f5fa9fab86b410e74374e43c830f4342b64f83"',
))

# 2. CHAPTER_SOURCE[105]
a = ('    104: "Paper 086 (Abe, \'Generalized Jacquet modules of parabolically induced representations\', Publ. Res. Inst. Math. Sci. 48 (2012), 419-473)",\n')
subs.append((a, a +
    '    105: "Paper 087 (Aizenbud & Gourevitch, \'Schwartz functions on Nash manifolds\', arXiv:0704.2891v3)",\n'))

# 3. OVERRIDES for 105.1.3 and 105.1.6, before the 104.1.3 entry
a = '    "1.1.1/1.1.1/104.1.3": (\n'
new = '''    "1.1.1/1.1.1/105.1.3": (
        "True",
        "verified",
        "The house check for Paper 087, run by Emise "
        "2026-11-25: the held text (88,541 bytes -- the "
        "arXiv PDF of the version of record, "
        "arXiv:0704.2891v3, fetched once from arXiv and "
        "extracted whole with pdftotext) recomputed and "
        "searched by declaration through the house "
        "pre-processor's check harness (p089.check -- "
        "fifty declarations, fifty pass: the text "
        "stamping its own arXiv form on its first page; "
        "the authors and their Weizmann address "
        "closing; the citing chapter's bibliography "
        "carrying the work in journal form entire, and "
        "its body's spend standing at Lemma 5.5.3 and "
        "Corollary 5.5.4; Papers 083 and 085's "
        "bibliographies carrying it as their references "
        "[2] and [1], Paper 085's preliminaries spending "
        "it at its Section 5; the theorems standing at "
        "their numbers; the bibliography's thirteen "
        "closing as two in-queue and eleven new by the "
        "named hand fallback; the queue preserved with "
        "rank 57 queued and cited by Chapter 54 alone; "
        "and the hand checks beside them (verify_hand.py "
        "-- forty-five checks: the section heads standing "
        "in the flattened text, the designed items at "
        "their measured counts, the bibliography read "
        "entire, the frontier hand-verified entire, the "
        "authors' standings) -- with four designed items "
        "standing in the check, quoted byte-exact and "
        "filed unresolved, none touching a filed claim; "
        "the proofs themselves attributed to their "
        "authors, no solver run from this desk",
    ),
    "1.1.1/1.1.1/105.1.6": (
        "True",
        "verified",
        "The author check for Paper 087, run by Emise "
        "2026-11-25 under charter rule 15: the held "
        "text scanned entire (88,541 bytes; no "
        "'phext', 'phextura', 'exocortex', 'mirrorborn', "
        "'cyoa', 'sbor', 'bickford' or 'scroll' -- all "
        "zero; the word 'coordinate' standing twice, "
        "both in its ordinary mathematical sense); the "
        "built tracker scanned for the authors' full "
        "names ('Avraham Aizenbud' and 'Dmitry "
        "Gourevitch' nowhere -- both new to the book by "
        "full name; the bare surnames 'Aizenbud' and "
        "'Gourevitch' nine times each, every one inside "
        "this work's own citations in Chapter 54's "
        "records and Papers 083 and 085's bibliography "
        "and frontier scrolls; the work standing in the "
        "book before its filing as queue rank 57 and as "
        "Papers 083 and 085's references [2] and [1]); "
        "Will's Twitter archive searched entire "
        "(twenty-one files, 168,563,526 characters; "
        "neither surname, neither full name, the title "
        "and the journal -- all zero); the web searched "
        "for the work and for the authors' names with "
        "phext, exocortex and mirrorborn: no tie of "
        "any kind, the returns being the authors' "
        "mathematical record entire (the Weizmann "
        "Institute; the Levitzky Prize, Gourevitch "
        "2013 and Aizenbud 2015)",
    ),
''' + a
subs.append((a, new))

# 4. CLAIM_TIGHTEN for 105.1.1 / 105.1.3 / 105.1.6, after the
# 104.1.6 entry (anchored on its unique tail)
a = 'the cluster\'s pole removal naming this filing\'s lemmas before the walk reached them",\n'
new = a + '''    "1.1.1/1.1.1/105.1.1": "Paper 087 delta: the Schwartz-functions-on-Nash-manifolds paper (Aizenbud & Gourevitch) -- the work the queue carried as a work record (rank 57, w:aizenbud|2008, its title carrying extraction noise and its authors standing as 'A. Aizenbud, D. Gourevitch', cited by Chapter 54), identified as Chapter 54's bibliography entry [AG08] in the journal form (Int. Math. Res. Not. IMRN 2008, no. 5, Art. ID rnm155), spent by that chapter's body for the Borel-lemma facts including exhaustivity at its Lemma 5.5.3 and Corollary 5.5.4, carried by Paper 083's chapter as its reference [2], and standing under Paper 085's preliminaries as its reference [1], its Schwartz sections of tempered bundles generalizing this work's Section 5 -- and filed at its source: the Schwartz sections bounded under every Nash differential operator, the tempered sections majorated by Nash functions, the generalized sections as the Schwartz dual, all in the restricted topology where covers are finite; extension by zero and its characterization as the sections flat on the complement; the tempered partition of unity; extension from closed submanifolds with jet control; the supported generalized sections filtered by transversal degree, the cited pair themselves; and the Nash tubular neighborhood beneath the reductions -- eleven concepts (1.2.974-1.2.984), no held concept revised (1.2.958, 1.2.959, 1.2.955 and 1.2.960 weighed and held: each states its own paper's construction truly; this work's definitions are the ground Paper 085's scrolls import by citation, and its cited pair is the dual side of the statement 1.2.959 files, a different statement about a different space), no foundation laid, cluster AR extended (its seventh paper; the substrate the cluster's Frechet representation theory stands on, the founding chapter's spend and Paper 085's definitions both presupposing it), cluster J weighed a thirty-fourth time and not joined (the work defines and constructs; its operator test is a property of the judged object itself, not a verdict consulted from a reference distinct from it; no testimony on Q288, Q323 untouched; 1.2.716 remains J's only resident), the infrastructure alternative declined an eighteenth time under Chapter 84's restated condition, two claims by receipt (the house check at 105.1.3 -- fifty declarations, fifty pass, and forty-five hand checks beside them; the author check at 105.1.6), queue rank 57 of the reference frontier, leg 51 of the network walk, a pre-processed pass, outside the pre-registered sample, no seal -- FILED ON THE ENTIRE TEXT: the arXiv PDF of the version of record (arXiv:0704.2891v3 [math.AG] 5 Dec 2007, the final arXiv version, the text of the journal article all three citing records cite), held whole, the held scope stated at 105.1.1 -- the concept ledger reaching 984 canonical concepts, across the 980 line set by Restructuring Pass #45, Restructuring Pass #46 standing due before Paper 088",
    "1.1.1/1.1.1/105.1.3": "Paper 087 house check: the held text recomputed by Emise on 2026-11-25 (fifty declarations through the house pre-processor, fifty pass -- the arXiv form self-stamped on the text's first page, the authors and their Weizmann address closing, the citations closing in the citing records (Chapter 54's bibliography in journal form entire and its body's spend standing at Lemma 5.5.3 and Corollary 5.5.4; Paper 083's reference [2]; Paper 085's reference [1] spent at its Section 5 in the preliminaries), the theorems standing at their numbers, the bibliography's thirteen closing as two in-queue and eleven new by the named hand fallback, the queue preserved with rank 57 queued and cited by Chapter 54 alone; and the hand checks -- the section heads standing in the flattened text, the designed items at their measured counts, the bibliography read entire, the frontier hand-verified entire, the authors' standings) -- with the check working as designed against the work's own text: four designed items standing in it, quoted byte-exact and filed unresolved, none touching a filed claim; the proofs attributed, the check verifying the record of the claims and not the mathematics",
    "1.1.1/1.1.1/105.1.6": "Paper 087 author check (charter rule 15): no phext tie and no use without naming found, by checks Emise ran at intake; both authors new to the book as researchers by full name (Avraham Aizenbud and Dmitry Gourevitch, their full names standing nowhere in the built tracker before this filing, the bare surnames nine times each inside this work's own citations), entered fresh at 1.5.6, not drawn; the work itself already standing in the book as queue rank 57 out of the founding chapter's bibliography and as a cited ground inside Papers 083 and 085's chapters -- the cluster's preliminaries resting on this filing's definitions before the walk reached them",
'''
subs.append((a, new))

# 5. override_evidence for 105.1.3 / 105.1.6, before the
# 104.1.3 entry (anchored on its unique head)
a = '        "1.1.1/1.1.1/104.1.3": "Emise\'s own recomputation'
new = '''        "1.1.1/1.1.1/105.1.3": "Emise's own recomputation of 2026-11-25 over the held text (88,541 bytes, the arXiv PDF of the version of record fetched once and extracted whole), the declarations run through the house pre-processor's harness (run record on ni-knight, ~/p089-check) and the hand work by verify_hand.py, recorded at 105.1.3 of the built phext",
        "1.1.1/1.1.1/105.1.6": "the checks recorded in the scroll itself, run by Emise 2026-11-25 (the held text scanned entire for 'phext', 'phextura', 'exocortex', 'mirrorborn', 'cyoa', 'sbor', 'bickford' and 'scroll' — all zero, the two 'coordinate' standings the word in its ordinary sense; the built tracker scanned for the full names — 'Avraham Aizenbud' and 'Dmitry Gourevitch' nowhere, both new to the book by full name, the surnames standing nine times each inside this work's own citations; Will's Twitter archive searched entire as data — neither author's name, nor the work's title; the web searched for this check, the work by its exact title and the authors' names with phext, exocortex and mirrorborn — no tie)",
''' + a
subs.append((a, new))

# 6. concept_source branch
a = '''    if scroll_no <= 973:
        return "Paper 086 (Abe, 'Generalized Jacquet modules of parabolically induced representations', Publ. Res. Inst. Math. Sci. 48 (2012), 419-473)"
'''
subs.append((a, a + '''    if scroll_no <= 984:
        return "Paper 087 (Aizenbud & Gourevitch, 'Schwartz functions on Nash manifolds', arXiv:0704.2891v3)"
'''))

for old, new in subs:
    n = src.count(old)
    assert n == 1, f"anchor occurs {n} times (need exactly 1): {old[:70]!r}"
for old, new in subs:
    src = src.replace(old, new, 1)
    print("applied:", old[:60].replace("\n", " "))
P.write_text(src, encoding="utf-8")
print("extractor patched;", len(src), "chars")
