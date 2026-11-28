#!/usr/bin/env python3
"""Patch extract_registry.py for Paper 089: the expected sha
becomes this pass's first-build sha; CHAPTER_SOURCE gains 107;
OVERRIDES and override_evidence gain the two by-receipt scrolls
(107.1.3 house check, 107.1.6 author check); CLAIM_TIGHTEN gains
107.1.1, 107.1.3 and 107.1.6; concept_source gains the <= 1007
branch. Every anchor is asserted to occur exactly once, read
from the live extractor's bytes, before anything is written.
Mirrors p090/patch_extractor.py."""
import pathlib

P = pathlib.Path("/home/hatch/workspace/research-tracker/epistemic/extract_registry.py")
src = P.read_text(encoding="utf-8")

subs = []

# 1. EXPECTED_SHA -> this pass's first-build sha
subs.append((
    '"7c31f78c191837b66db5535809fb56b50bf2023843eb2452c1d452446d62cbad"',
    '"0a69dfc5b8ab960455c8f8555955359ca09ecf4375c00ae376697d49f7a3a93e"',
))

# 2. CHAPTER_SOURCE[107]
a = ('    106: "Paper 088 (Vogan, \'Unitary representations and complex analysis\', Lecture Notes in Math. 1931 (2008), 259-344)",\n')
subs.append((a, a +
    '    107: "Paper 089 (Casselman, Hecht & Milicic, \'Bruhat filtrations and Whittaker vectors for real groups\', Proc. Sympos. Pure Math. 68 (2000), 151-190)",\n'))

# 3. OVERRIDES for 107.1.3 and 107.1.6, before the 106.1.3 entry
a = '    "1.1.1/1.1.1/106.1.3": (\n'
new = '''    "1.1.1/1.1.1/107.1.3": (
        "True",
        "verified",
        "The house check for Paper 089, run by Emise "
        "2026-11-25: the held text (139,805 bytes -- the "
        "published proceedings version itself, fetched "
        "once from the first author's own UBC papers "
        "page and extracted whole with pdftotext) "
        "recomputed and searched by declaration through "
        "the house pre-processor's check harness "
        "(p091.check -- fifty-one declarations, "
        "fifty-one pass: the text stamping its own "
        "title, the three authors' full names, the "
        "proceedings form, the dedication, the "
        "classification 22E46/11F70 and the authors' "
        "addresses and emails closing; the citing "
        "chapter's bibliography carrying the work as "
        "[CHM00] in the proceedings form entire, and "
        "its body's two spends standing -- the direct "
        "proof 'building on [CHM00]' and the Borel-lemma "
        "facts at '[CHM00, Section 2]'; Paper 083's "
        "introduction spending it in one sentence as "
        "its [8]; Paper 086's text spending '[CHM00, "
        "Theorem 5.12]' at its Remark 3.8, the theorem "
        "standing in the held text at its number; the "
        "theorems standing at their numbers; the "
        "bibliography's thirty closing as three "
        "in-queue, seven already standing at the walk's "
        "would-be frontier and twenty new, the frontier "
        "hand-verified entire after the tool returned "
        "0/0/30 on noisy keys; the queue preserved "
        "with rank 59 queued and cited by Chapter 54; "
        "and the hand checks beside them "
        "(verify_hand.py -- forty checks: the contents "
        "heads standing in the flattened text, the "
        "designed items at their measured counts, the "
        "bibliography read entire, the citing chain, "
        "the author's standings) -- with eight designed "
        "items standing in the check, quoted byte-exact "
        "and filed unresolved, none touching a filed "
        "claim; the proofs themselves attributed to "
        "their authors, no solver run from this desk",
    ),
    "1.1.1/1.1.1/107.1.6": (
        "True",
        "verified",
        "The author check for Paper 089, run by Emise "
        "2026-11-25 under charter rule 15: the held "
        "text scanned entire (139,805 bytes; no "
        "'phext', 'phextura', 'exocortex', 'mirrorborn', "
        "'cyoa', 'sbor', 'bickford' or 'scroll' -- all "
        "zero; the word 'coordinate' standing four "
        "times, every one in its ordinary mathematical "
        "sense); the built tracker scanned for the "
        "authors' full names ('William Casselman', "
        "'Henryk Hecht', 'Dragan Milicic' and 'Dragan "
        "Miličić' -- all nowhere as "
        "contiguous strings -- the authors new to the "
        "book by full name, holding no researcher "
        "entries; the surnames standing 250, 32 and 15 "
        "times, every standing inside the cluster's "
        "citations and concept names -- the "
        "Casselman-Jacquet functor, Casselman's "
        "comparison theorem, Hecht-Schmid, and this "
        "work's own citations; the work standing in "
        "the book before its filing as queue rank 59); "
        "Will's Twitter archive searched entire "
        "(twenty-one files, 168,563,526 characters; "
        "all three surnames and the title fragment -- "
        "all zero); the web searched for the authors "
        "with the system's terms: no tie of any kind, "
        "the returns being the authors' mathematical "
        "records entire (their university pages, the "
        "proceedings volume, their papers)",
    ),
''' + a
subs.append((a, new))

# 4. CLAIM_TIGHTEN for 107.1.1 / 107.1.3 / 107.1.6, after the
# 106.1.6 entry (anchored on its unique tail)
a = 'naming this filing\'s conjecture before the walk reached it",\n'
new = a + '''    "1.1.1/1.1.1/107.1.1": "Paper 089 delta: the Bruhat-filtrations-and-Whittaker-vectors paper (Casselman, Hecht & Milicic) -- the work the queue carried as a work record (rank 59, w:casselman|2000, its title carrying the proceedings tail and its authors standing as initials, cited by Chapter 54), identified as Chapter 54's bibliography entry [CHM00] in the proceedings form (in The Mathematical Legacy of Harish-Chandra, Proc. Sympos. Pure Math., vol. 68, Amer. Math. Soc., 2000, pp. 151-190), spent by that chapter's body for its comparison proof's foundation and for Borel-lemma facts at its Section 2, summarized by Paper 083's introduction in one sentence as its reference [8], and spent by Paper 086's text for the Bruhat filtration itself and for its Theorem 5.12 -- and filed at its source: the relative Schwartz space and its tempered dual, tempered distributions supported on a submanifold with the transversal-degree filtration, the stratification machine and its graded object, the Bruhat filtration of the smooth principal series and the graded pieces over a cell, the twisted-regular vanishing engine and its dual with the one-dimensional Whittaker homology, the dimension theorem for Whittaker vectors in smooth principal series, the restriction isomorphism to the open cell, the sheaf of Whittaker vectors with the Jacquet integral's holomorphic continuation, and the Whittaker functor -- exact on the moderate-growth category, with multiplicity one for linear quasisplit groups -- eleven concepts (1.2.997-1.2.1007), no held concept revised (1.2.505, 1.2.508, 1.2.952 and 1.2.963 weighed and held: each states its own paper's construction truly; the founding form is filed here, not read back into the descendants that refine it), no foundation laid, cluster AR extended (its ninth paper; the filtration theory the cluster's comparison theorems are built on, the founding chapter citing this work for its proof's foundation), cluster J weighed a thirty-sixth time and not joined (the work constructs and computes; no mechanism consults a reference distinct from the judged object for a verdict spent inside the computation; no testimony on Q288, Q323 untouched; 1.2.716 remains J's only resident), the infrastructure alternative declined a twentieth time under Chapter 84's restated condition, two claims by receipt (the house check at 107.1.3 -- fifty-one declarations, fifty-one pass, and forty hand checks beside them; the author check at 107.1.6), queue rank 59 of the reference frontier, leg 53 of the network walk, a pre-processed pass, outside the pre-registered sample, no seal -- FILED ON THE ENTIRE TEXT: the published version itself (the proceedings text the citing records cite), held whole from the first author's own page, the held scope stated at 107.1.1 -- the concept ledger reaching 1,007 canonical concepts, crossing the 1,000 line set by Restructuring Pass #46 beside Paper 110, at this filing's fourth concept, the Bruhat filtration itself",
    "1.1.1/1.1.1/107.1.3": "Paper 089 house check: the held text recomputed by Emise on 2026-11-25 (fifty-one declarations through the house pre-processor, fifty-one pass -- the identity self-stamped in the text (the title, the three authors' full names, the proceedings form and volume, the dedication to Harish-Chandra's memory, the classification 22E46/11F70, the authors' university addresses and emails), the version closing against the citing records (Chapter 54's bibliography in the proceedings form entire and its body's two spends standing; Paper 083's introduction sentence and its [8]; Paper 086's '[CHM00, Theorem 5.12]' spend), the theorems standing at their numbers, the bibliography's thirty closing as three in-queue, seven already standing at the would-be frontier and twenty new, the frontier hand-verified entire after the tool's 0/0/30 on noisy keys, the queue preserved with rank 59 queued and cited by Chapter 54; and the hand checks -- the contents heads standing in the flattened text, the designed items at their measured counts, the bibliography read entire, the citing chain, the author's standings) -- with the check working as designed against the work's own text: eight designed items standing in it, quoted byte-exact and filed unresolved, none touching a filed claim; the proofs attributed, the check verifying the record of the claims and not the mathematics",
    "1.1.1/1.1.1/107.1.6": "Paper 089 author check (charter rule 15): no phext tie and no use without naming found, by checks Emise ran at intake; the authors new to the book as researchers by full name (William Casselman, Henryk Hecht and Dragan Milicic, their full names standing nowhere in the built tracker before this filing, the surnames standing 250, 32 and 15 times inside the cluster's citations and concept names), entered fresh at 1.5.6, not drawn; the work itself already standing in the book as queue rank 59 out of the founding chapter's bibliography, as Paper 083's reference [8] and as the third member of the founding chapter's Borel-lemma trio -- the cluster spending this filing's construction for fifty-three chapters before the walk reached it",
'''
subs.append((a, new))

# 5. override_evidence for 107.1.3 / 107.1.6, before the
# 106.1.3 entry (anchored on its unique head)
a = '        "1.1.1/1.1.1/106.1.3": "Emise\'s own recomputation'
new = '''        "1.1.1/1.1.1/107.1.3": "Emise's own recomputation of 2026-11-25 over the held text (139,805 bytes, the published proceedings version fetched once from the first author's own UBC papers page and extracted whole), the declarations run through the house pre-processor's harness (run record on ni-knight, ~/p091-check) and the hand work by verify_hand.py, recorded at 107.1.3 of the built phext",
        "1.1.1/1.1.1/107.1.6": "the checks recorded in the scroll itself, run by Emise 2026-11-25 (the held text scanned entire for 'phext', 'phextura', 'exocortex', 'mirrorborn', 'cyoa', 'sbor', 'bickford' and 'scroll' — all zero, the four 'coordinate' standings the word in its ordinary sense; the built tracker scanned for the full names — 'William Casselman', 'Henryk Hecht' and 'Dragan Milicic' in either spelling nowhere, the authors new to the book by full name, the surnames standing 250, 32 and 15 times inside the cluster's citations and concept names; Will's Twitter archive searched entire as data — none of the surnames, nor the title fragment; the web searched for this check, the authors by name with the system's terms — no tie)",
''' + a
subs.append((a, new))

# 6. concept_source branch
a = '''    if scroll_no <= 996:
        return "Paper 088 (Vogan, 'Unitary representations and complex analysis', Lecture Notes in Math. 1931 (2008), 259-344)"
'''
subs.append((a, a + '''    if scroll_no <= 1007:
        return "Paper 089 (Casselman, Hecht & Milicic, 'Bruhat filtrations and Whittaker vectors for real groups', Proc. Sympos. Pure Math. 68 (2000), 151-190)"
'''))

for old, new in subs:
    n = src.count(old)
    assert n == 1, f"anchor occurs {n} times (need exactly 1): {old[:70]!r}"
for old, new in subs:
    src = src.replace(old, new, 1)
    print("applied:", old[:60].replace("\n", " "))
P.write_text(src, encoding="utf-8")
print("extractor patched;", len(src), "chars")
