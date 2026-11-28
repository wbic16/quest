#!/usr/bin/env python3
"""Patch extract_registry.py for Paper 088: the expected sha
becomes this pass's first-build sha; CHAPTER_SOURCE gains 106;
OVERRIDES and override_evidence gain the two by-receipt scrolls
(106.1.3 house check, 106.1.6 author check); CLAIM_TIGHTEN gains
106.1.1, 106.1.3 and 106.1.6; concept_source gains the <= 996
branch. Every anchor is asserted to occur exactly once, read
from the live extractor's bytes, before anything is written.
Mirrors p089/patch_extractor.py."""
import pathlib

P = pathlib.Path("/home/hatch/workspace/research-tracker/epistemic/extract_registry.py")
src = P.read_text(encoding="utf-8")

subs = []

# 1. EXPECTED_SHA -> this pass's first-build sha
subs.append((
    '"7089866babab93038845465493d7ef803b7c9a22bc76fd1e84bf06ecdf9c4a73"',
    '"7c31f78c191837b66db5535809fb56b50bf2023843eb2452c1d452446d62cbad"',
))

# 2. CHAPTER_SOURCE[106]
a = ('    105: "Paper 087 (Aizenbud & Gourevitch, \'Schwartz functions on Nash manifolds\', arXiv:0704.2891v3)",\n')
subs.append((a, a +
    '    106: "Paper 088 (Vogan, \'Unitary representations and complex analysis\', Lecture Notes in Math. 1931 (2008), 259-344)",\n'))

# 3. OVERRIDES for 106.1.3 and 106.1.6, before the 105.1.3 entry
a = '    "1.1.1/1.1.1/105.1.3": (\n'
new = '''    "1.1.1/1.1.1/106.1.3": (
        "True",
        "verified",
        "The house check for Paper 088, run by Emise "
        "2026-11-25: the held text (218,697 bytes -- the "
        "author's final version of 2 January 2008, "
        "fetched once from his MIT papers page and "
        "extracted whole with pdftotext) recomputed and "
        "searched by declaration through the house "
        "pre-processor's check harness (p090.check -- "
        "fifty declarations, fifty pass: the text "
        "stamping its own title and the author's full "
        "name on its first page, with his MIT address, "
        "his email, the NSF grant and the classification "
        "closing; the citing chapter's bibliography "
        "carrying the work as [Vog08] in the LNM form "
        "entire, and its body's spend standing at "
        "Conjecture 10.3 in Section 10; Paper 084's "
        "bibliography carrying it as its reference "
        "[19] in the same form, and Paper 036's "
        "acknowledgements thanking the author by name; "
        "the theorems standing at their numbers; the "
        "bibliography's twenty-four closing as two "
        "in-queue and twenty-two new by the named hand "
        "fallback; the queue preserved with rank 58 "
        "queued and cited by Chapter 54 alone; and the "
        "hand checks beside them (verify_hand.py -- "
        "thirty-two checks: the contents heads standing "
        "in the flattened text, the designed items at "
        "their measured counts, the bibliography read "
        "entire, the frontier hand-verified entire, "
        "the author's standings) -- with five designed "
        "items standing in the check, quoted byte-exact "
        "and filed unresolved, none touching a filed "
        "claim; the proofs themselves attributed to "
        "their author, no solver run from this desk",
    ),
    "1.1.1/1.1.1/106.1.6": (
        "True",
        "verified",
        "The author check for Paper 088, run by Emise "
        "2026-11-25 under charter rule 15: the held "
        "text scanned entire (218,697 bytes; no "
        "'phext', 'phextura', 'exocortex', 'mirrorborn', "
        "'cyoa', 'bickford' or 'scroll' -- all zero; "
        "the one 'sbor' substring standing inside the "
        "name 'Casselman-Osborne', and the word "
        "'coordinate' standing five times, every one "
        "in its ordinary mathematical sense); the built "
        "tracker scanned for the author's full names "
        "('David A. Vogan' and 'David Vogan' nowhere as "
        "contiguous strings -- the author new to the "
        "book by full name, holding no researcher "
        "entry; the bare surname 'Vogan' nine times, "
        "every one inside this work's own citations in "
        "Chapter 54's records and Papers 083, 084 and "
        "085's frontier and bibliography scrolls, and "
        "Chapter 105's forward pointer; the work "
        "standing in the book before its filing as "
        "queue rank 58); Will's Twitter archive "
        "searched entire (twenty-one files, 168,563,526 "
        "characters; the surname, the title and "
        "'cohomological induction' -- all zero); the "
        "web searched for the author with phext: no "
        "tie of any kind, the returns being the "
        "author's mathematical record entire (MIT; "
        "the Levi L. Conant Prize; the presidency of "
        "the American Mathematical Society; the "
        "National Academy of Sciences; the Atlas of "
        "Lie Groups project)",
    ),
''' + a
subs.append((a, new))

# 4. CLAIM_TIGHTEN for 106.1.1 / 106.1.3 / 106.1.6, after the
# 105.1.6 entry (anchored on its unique tail)
a = 'the cluster\'s preliminaries resting on this filing\'s definitions before the walk reached them",\n'
new = a + '''    "1.1.1/1.1.1/106.1.1": "Paper 088 delta: the unitary-representations-and-complex-analysis paper (Vogan) -- the work the queue carried as a work record (rank 58, w:vogan|2008, its title carrying extraction noise and its author standing as 'D. A. Vogan', cited by Chapter 54), identified as Chapter 54's bibliography entry [Vog08] in the LNM form (in Representation Theory and Complex Analysis, Lecture Notes in Math. 1931, Springer, 2008, pp. 259-344), spent by that chapter's body for the broader comparison problem for canonical globalizations at its Conjecture 10.3, carried by Paper 084's chapter as its reference [19], and thanked in Paper 036's acknowledgements -- and filed at its source: the four canonical globalizations of a Harish-Chandra module and the unitarity problem they serve, the Casselman-Wallach canonicity of the measuring norms, the sequence-space forms of the completions, real parabolic induction in the compact picture, the measurable complex partial flag varieties, the maximal Hausdorff quotient, cohomological parabolic induction in its maximal (Wong) and minimal (Bratten, through compact supports and Serre duality) forms, the dominance transfer theorem, and invariant Hermitian forms read as cohomology classes on the product with the opposite manifold, with a unitary representation built by completing one -- twelve concepts (1.2.985-1.2.996), no held concept revised (1.2.500, 1.2.496 and 1.2.499 weighed and held: each states its own paper's construction truly; the general theories are filed here, not read back into the scrolls that spend them), no foundation laid, cluster AR extended (its eighth paper; the theory of completions the cluster's comparison theorems presuppose, the founding chapter citing this work for the broadest form of its own problem), cluster J weighed a thirty-fifth time and not joined (the work constructs and classifies; its Hermitian-form test is a self-duality property of the judged object itself, not a verdict consulted from a reference distinct from it; no testimony on Q288, Q323 untouched; 1.2.716 remains J's only resident), the infrastructure alternative declined a nineteenth time under Chapter 84's restated condition, two claims by receipt (the house check at 106.1.3 -- fifty declarations, fifty pass, and thirty-two hand checks beside them; the author check at 106.1.6), queue rank 58 of the reference frontier, leg 52 of the network walk, a pre-processed pass, outside the pre-registered sample, no seal -- FILED ON THE ENTIRE TEXT: the author's final version of 2 January 2008 (the text of the published LNM 1931 chapter the citing records cite), held whole, the held scope stated at 106.1.1 -- the concept ledger reaching 996 canonical concepts, four short of the 1,000 line set by Restructuring Pass #46 beside Paper 110",
    "1.1.1/1.1.1/106.1.3": "Paper 088 house check: the held text recomputed by Emise on 2026-11-25 (fifty declarations through the house pre-processor, fifty pass -- the identity self-stamped on the text's first page (the title, the author's full name, his MIT address and email, the NSF grant DMS-9721441, the classification 22E46), the version closing against the citing records (Chapter 54's bibliography in the LNM form entire and its body's spend standing at Conjecture 10.3; Paper 084's reference [19]; Paper 036's acknowledgements thanking the author), the theorems standing at their numbers, the bibliography's twenty-four closing as two in-queue and twenty-two new by the named hand fallback, the queue preserved with rank 58 queued and cited by Chapter 54 alone; and the hand checks -- the contents heads standing in the flattened text, the designed items at their measured counts, the bibliography read entire, the frontier hand-verified entire, the author's standings) -- with the check working as designed against the work's own text: five designed items standing in it, quoted byte-exact and filed unresolved, none touching a filed claim; the proofs attributed, the check verifying the record of the claims and not the mathematics",
    "1.1.1/1.1.1/106.1.6": "Paper 088 author check (charter rule 15): no phext tie and no use without naming found, by checks Emise ran at intake; the author new to the book as a researcher by full name (David A. Vogan Jr., his full name standing nowhere in the built tracker before this filing in either form, the bare surname nine times inside this work's own citations), entered fresh at 1.5.6, not drawn; the work itself already standing in the book as queue rank 58 out of the founding chapter's bibliography and as a cited ground inside Paper 084's chapter -- the founding chapter's broader comparison problem naming this filing's conjecture before the walk reached it",
'''
subs.append((a, new))

# 5. override_evidence for 106.1.3 / 106.1.6, before the
# 105.1.3 entry (anchored on its unique head)
a = '        "1.1.1/1.1.1/105.1.3": "Emise\'s own recomputation'
new = '''        "1.1.1/1.1.1/106.1.3": "Emise's own recomputation of 2026-11-25 over the held text (218,697 bytes, the author's final version of 2 January 2008 fetched once from his MIT papers page and extracted whole), the declarations run through the house pre-processor's harness (run record on ni-knight, ~/p090-check) and the hand work by verify_hand.py, recorded at 106.1.3 of the built phext",
        "1.1.1/1.1.1/106.1.6": "the checks recorded in the scroll itself, run by Emise 2026-11-25 (the held text scanned entire for 'phext', 'phextura', 'exocortex', 'mirrorborn', 'cyoa', 'sbor', 'bickford' and 'scroll' — all zero but the one 'sbor' substring inside the name 'Casselman-Osborne', the five 'coordinate' standings the word in its ordinary sense; the built tracker scanned for the full names — 'David A. Vogan' and 'David Vogan' nowhere, the author new to the book by full name, the surname standing nine times inside this work's own citations; Will's Twitter archive searched entire as data — neither the author's name, nor the work's title, nor 'cohomological induction'; the web searched for this check, the author by name with phext — no tie)",
''' + a
subs.append((a, new))

# 6. concept_source branch
a = '''    if scroll_no <= 984:
        return "Paper 087 (Aizenbud & Gourevitch, 'Schwartz functions on Nash manifolds', arXiv:0704.2891v3)"
'''
subs.append((a, a + '''    if scroll_no <= 996:
        return "Paper 088 (Vogan, 'Unitary representations and complex analysis', Lecture Notes in Math. 1931 (2008), 259-344)"
'''))

for old, new in subs:
    n = src.count(old)
    assert n == 1, f"anchor occurs {n} times (need exactly 1): {old[:70]!r}"
for old, new in subs:
    src = src.replace(old, new, 1)
    print("applied:", old[:60].replace("\n", " "))
P.write_text(src, encoding="utf-8")
print("extractor patched;", len(src), "chars")
