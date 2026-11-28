#!/usr/bin/env python3
"""Patch extract_registry.py for Paper 090: the expected sha
becomes this pass's first-build sha; CHAPTER_SOURCE gains 108;
OVERRIDES and override_evidence gain the two by-receipt scrolls
(108.1.3 house check, 108.1.6 author check); CLAIM_TIGHTEN gains
108.1.1, 108.1.3 and 108.1.6; concept_source gains the <= 1016
branch. Every anchor is asserted to occur exactly once, read
from the live extractor's bytes, before anything is written.
Mirrors p091/patch_extractor.py."""
import pathlib

P = pathlib.Path("/home/hatch/workspace/research-tracker/epistemic/extract_registry.py")
src = P.read_text(encoding="utf-8")

subs = []

# 1. EXPECTED_SHA -> this pass's first-build sha
subs.append((
    '"0a69dfc5b8ab960455c8f8555955359ca09ecf4375c00ae376697d49f7a3a93e"',
    '"d2a1adea21ede32c5daefe6722ca9099c7f2e73c62b9a70b7e9886aac75eeeba"',
))

# 2. CHAPTER_SOURCE[108]
a = ('    107: "Paper 089 (Casselman, Hecht & Milicic, \'Bruhat filtrations and Whittaker vectors for real groups\', Proc. Sympos. Pure Math. 68 (2000), 151-190)",\n')
subs.append((a, a +
    '    108: "Paper 090 (Hecht & Taylor, \'A remark on Casselman\'s comparison theorem\', Progr. Math. 158 (1998), 139-146)",\n'))

# 3. OVERRIDES for 108.1.3 and 108.1.6, before the 107.1.3 entry
a = '    "1.1.1/1.1.1/107.1.3": (\n'
new = '''    "1.1.1/1.1.1/108.1.3": (
        "True",
        "verified",
        "The house check for Paper 090, run by Emise "
        "2026-11-25: the held text (4,898 bytes -- the "
        "publisher's preview PDF, the work's pp. 139-140 "
        "entire, fetched once from the publisher's "
        "preview service and extracted with pdftotext) "
        "recomputed and searched by declaration through "
        "the house pre-processor's check harness "
        "(p092.check -- thirty-five declarations, "
        "thirty-five pass: the held pages stamping "
        "their own title and the two authors' full "
        "names, the volume's footer carrying the "
        "editors' names and the 1998 imprint; the "
        "publisher's chapter record closing -- its DOI, "
        "editors, citation form and eight references; "
        "the citing records agreeing with it field for "
        "field -- Chapter 54's bibliography carrying "
        "the work as [HT98] in the proceedings form "
        "entire, and its body's two spends standing: "
        "the deduction sentence at its front and the "
        "Proposition 3 citation inside its Theorem 5.1 "
        "proof; Paper 084's bibliography carrying it "
        "as [12] and its Section 5 recalling the proof "
        "of Proposition 3 entire; Paper 085's text not "
        "citing the work; the three numbered results "
        "standing once each in the held text -- "
        "Theorem 1, Proposition 2, Proposition 3 -- "
        "with the reduction between them; the "
        "bibliography's eight closing as one in-queue, "
        "five already standing at the walk's would-be "
        "frontier and two new, the frontier "
        "hand-verified entire after the tool returned "
        "0/0/0 on a bibliography the held pages do not "
        "carry; the queue preserved with rank 60 "
        "queued and cited by Chapter 54; and the hand "
        "checks beside them (verify_hand.py -- "
        "twenty-four checks: the census cross-check, "
        "the publisher's record, the citing chain, "
        "the frontier standings re-verified, the "
        "author's standings, the filing arithmetic) "
        "-- with the designed items standing in the "
        "check, filed at 108.1.4: the extraction's "
        "degraded glyphs for the paper's displayed "
        "mathematics and the text's own "
        "generalized/generalised spelling split, none "
        "touching a filed claim; the proofs themselves "
        "attributed to their authors, no solver run "
        "from this desk",
    ),
    "1.1.1/1.1.1/108.1.6": (
        "True",
        "verified",
        "The author check for Paper 090, run by Emise "
        "2026-11-25 under charter rule 15, four legs: "
        "the held text scanned entire (4,898 bytes; no "
        "'phext', 'phextura', 'exocortex', 'mirrorborn', "
        "'cyoa', 'sbor', 'bickford' or 'scroll' -- all "
        "zero; the word 'coordinate' zero times); the "
        "built tracker scanned for the authors' names "
        "-- the check splits: 'Henryk Hecht' standing "
        "six times, the author already in the book as "
        "a co-author of Paper 089, his surname standing "
        "58 times inside the cluster's citations and "
        "concept names; 'Joseph Taylor' and 'Joseph L. "
        "Taylor' nowhere as contiguous strings, the "
        "initials form standing once inside Paper "
        "085's bibliography for his own notes on "
        "locally convex spaces, the surname standing "
        "31 times, every standing another man's or the "
        "calculus's; the citing records scanned (in "
        "Chapter 54's held text Hecht five times and "
        "Taylor two; in Paper 084's, six and three -- "
        "every standing inside this work's citations "
        "and the proof-recalls); the web searched for "
        "the authors with the system's terms: no tie "
        "of any kind, the returns being the authors' "
        "mathematical records entire (both University "
        "of Utah; Taylor's 2016 obituary; Hecht "
        "emeritus)",
    ),
''' + a
subs.append((a, new))

# 4. CLAIM_TIGHTEN for 108.1.1 / 108.1.3 / 108.1.6, after the
# 107.1.6 entry (anchored on its unique tail)
a = 'for fifty-three chapters before the walk reached it",\n'
new = a + '''    "1.1.1/1.1.1/108.1.1": "Paper 090 delta: the remark-on-Casselman's-comparison-theorem paper (Hecht & Taylor) -- the work the queue carried as a work record (rank 60, w:hecht|1998, its title carrying the proceedings tail and its authors standing as initials, cited by Chapter 54), identified as Chapter 54's bibliography entry [HT98] in the proceedings form (in Geometry and Representation Theory of Real and p-adic Groups (Cordoba, 1995), Progr. Math., vol. 158, Birkhauser, Boston, MA, 1998, pp. 139-146), spent by that chapter's body twice -- for the minimal-parabolic deduction at its front and for Proposition 3 inside its proof of its Theorem 5.1 -- and carried by Paper 084 as its reference [12], its abstract naming the theorem and its Section 5 recalling the proof of Proposition 3 entire -- and filed at its source: Casselman's comparison theorem at a minimal parabolic, the two canonical globalizations, the minimal-globalization comparison, the reduction between globalizations, the principal-series reduction, generalized principal series, the u-homology as a finite-dimensional module, the remark's scope, and the unpublished theorem's proof state in 1998 -- nine concepts (1.2.1008-1.2.1016), no held concept revised (1.2.495, the founding chapter's globalization pair, its principal series and its homology weighed and held: each states its own paper's construction truly; the ancestors are filed here, not read back into the descendants), no foundation laid, cluster AR extended (its tenth paper; the deduction the cluster's founding chapter spends, the founding chapter citing this work for its reduction), cluster J weighed a thirty-seventh time and not joined (the work transports an isomorphism along an embedding; no mechanism consults a reference distinct from the judged object for a verdict spent inside the computation; no testimony on Q288, Q323 untouched; 1.2.716 remains J's only resident), the infrastructure alternative declined a twenty-first time under Chapter 84's restated condition, two claims by receipt (the house check at 108.1.3 -- thirty-five declarations, thirty-five pass, and twenty-four hand checks beside them; the author check at 108.1.6), queue rank 60 of the reference frontier, leg 54 of the network walk, a pre-processed pass, outside the pre-registered sample, no seal -- FILED ON A PARTIAL TEXT: the work's own pp. 139-140 entire (the publisher's preview), the publisher's chapter record entire, and the two citing records entire, the body beyond p. 140 not publicly readable in any reachable form, the held scope stated at 108.1.1 -- the concept ledger reaching 1,016 canonical concepts, the 1,020 line set by Restructuring Pass #47 beside Paper 115 not crossed, four short",
    "1.1.1/1.1.1/108.1.3": "Paper 090 house check: the held text recomputed by Emise on 2026-11-25 (thirty-five declarations through the house pre-processor, thirty-five pass -- the identity self-stamped in the held pages (the title, the two authors' full names, the volume's footer and imprint year), the version closing against the publisher's chapter record (its DOI, the editors, the citation form, the eight references) and the citing records (Chapter 54's [HT98] in the proceedings form entire and its body's two spends standing; Paper 084's [12] and its recall of the proof entire; Paper 085 not citing the work), the three numbered results standing once each with the reduction between them, the bibliography's eight closing as one in-queue, five already standing at the would-be frontier and two new, the frontier hand-verified entire after the tool's 0/0/0, the queue preserved with rank 60 queued and cited by Chapter 54; and the hand checks -- the census cross-check, the publisher's record, the citing chain, the frontier standings re-verified, the author's standings) -- with the check working as designed against the held record: the extraction's degraded glyphs and the text's generalized/generalised split standing in it, filed at 108.1.4, none touching a filed claim; the proofs attributed, the check verifying the record of the claims and not the mathematics",
    "1.1.1/1.1.1/108.1.6": "Paper 090 author check (charter rule 15): no phext tie and no use without naming found, by checks Emise ran at intake; the check splits -- Henryk Hecht already standing in the book as a researcher (a co-author of Paper 089, his full name standing six times before this filing), Joseph L. Taylor new to the book by full name (standing nowhere in the built tracker before this filing, the surname's thirty-one standings other men's and the calculus's, his own initials once inside Paper 085's bibliography for his notes), entered fresh at 1.5.6, not drawn; the work itself already standing in the book as queue rank 60 out of the founding chapter's bibliography, as Paper 084's reference [12], and as the deduction and the Proposition 3 the founding chapter spends",
'''
subs.append((a, new))

# 5. override_evidence for 108.1.3 / 108.1.6, before the
# 107.1.3 entry (anchored on its unique head)
a = '        "1.1.1/1.1.1/107.1.3": "Emise\'s own recomputation'
new = '''        "1.1.1/1.1.1/108.1.3": "Emise's own recomputation of 2026-11-25 over the held text (4,898 bytes, the publisher's preview PDF -- the work's pp. 139-140 entire -- fetched once and extracted with pdftotext), the publisher's chapter record and the citing chapters' held texts, the declarations run through the house pre-processor's harness (run record on ni-knight, ~/p092-check) and the hand work by verify_hand.py, recorded at 108.1.3 of the built phext",
        "1.1.1/1.1.1/108.1.6": "the checks recorded in the scroll itself, run by Emise 2026-11-25 (the held text scanned entire for 'phext', 'phextura', 'exocortex', 'mirrorborn', 'cyoa', 'sbor', 'bickford' and 'scroll' -- all zero, 'coordinate' zero; the built tracker scanned for the full names -- 'Joseph Taylor' and 'Joseph L. Taylor' nowhere, 'J. L. Taylor' once inside Paper 085's bibliography, 'Henryk Hecht' six times as Paper 089's co-author; the citing records scanned -- Hecht five and six times, Taylor two and three, every standing inside this work's citations; the web searched for this check, the authors by name with the system's terms -- no tie)",
''' + a
subs.append((a, new))

# 6. concept_source branch
a = '''    if scroll_no <= 1007:
        return "Paper 089 (Casselman, Hecht & Milicic, 'Bruhat filtrations and Whittaker vectors for real groups', Proc. Sympos. Pure Math. 68 (2000), 151-190)"
'''
subs.append((a, a + '''    if scroll_no <= 1016:
        return "Paper 090 (Hecht & Taylor, 'A remark on Casselman's comparison theorem', Progr. Math. 158 (1998), 139-146)"
'''))

for old, new in subs:
    n = src.count(old)
    assert n == 1, f"anchor occurs {n} times (need exactly 1): {old[:70]!r}"
for old, new in subs:
    src = src.replace(old, new, 1)
    print("applied:", old[:60].replace("\n", " "))
P.write_text(src, encoding="utf-8")
print("extractor patched;", len(src), "chars")
