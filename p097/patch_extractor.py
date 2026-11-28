#!/usr/bin/env python3
"""Paper 095 extractor patch: EXPECTED_SHA to the first
build, CHAPTER_SOURCE[113], OVERRIDES + evidence for
113.1.3 / 113.1.6, CLAIM_TIGHTEN entries, and the
concept_source branch bound. Mirror of p096's patch;
every substitution asserted to occur exactly once.
Every anchor was read from the live extractor's bytes
before this patch was written."""
import pathlib

P = pathlib.Path('/home/hatch/workspace/research-tracker/epistemic/extract_registry.py')
src = P.read_text(encoding='utf-8')

def rep(old, new, label):
    global src
    n = src.count(old)
    assert n == 1, f'{label}: occurs {n} times'
    src = src.replace(old, new)
    print('ok', label)

# 1. expected sha -> first build of the integrated builder
rep('EXPECTED_SHA = "8c0f5c81dee4b535991f53acff115a81b9a4e3612edbdaa002310ec33cc1b97e"',
    'EXPECTED_SHA = "531badc937ca837d3c45299fae78194039b62881bda2538b970f350d84d72036"',
    'sha')

# 2. chapter source
rep('    112: "Paper 094 (Wallach, \'Real Reductive Groups I\', Pure and Applied Mathematics 132, Academic Press (1988))",',
    '    112: "Paper 094 (Wallach, \'Real Reductive Groups I\', Pure and Applied Mathematics 132, Academic Press (1988))",\n'
    '    113: "Paper 095 (Hecht & Schmid, \'Characters, asymptotics and n-homology of Harish-Chandra modules\', Acta Mathematica 151 (1983), no. 1-2, 49-151)",',
    'chapter_source')

# 3. overrides
rep('    "1.1.1/1.1.1/112.1.3": (',
    '    "1.1.1/1.1.1/113.1.3": (\n'
    '        "True", "verified",\n'
    '        "the identification closes on the citing records entire, the spends close on the held bytes, all four spent items stand in the held text at their cited numbers, and the full text is held entire"\n'
    '    ),\n'
    '    "1.1.1/1.1.1/113.1.6": (\n'
    '        "True", "verified",\n'
    '        "Hecht already standing in the book from Paper 089\'s check and Schmid new by full name; the held text and the tracker searched entire and the web searched for a tie and none found; the open-record leg returning the mathematicians\' own record only"\n'
    '    ),\n'
    '    "1.1.1/1.1.1/112.1.3": (',
    'overrides')

# 4. override evidence
rep('    "1.1.1/1.1.1/112.1.3": "Paper 094 house check:',
    '    "1.1.1/1.1.1/113.1.3": "Paper 095 house check: the identification closes on held records entire (Chapter 54\'s [HS83] bibliography form; Paper 082\'s [HS83] entry with DOI 10.1007/BF02393204; Paper 084\'s bibliography printing \'Acta Math. 151 (1983), no. 1-2, 49-151\'; the held text\'s own title page and imprint agreeing -- Acta Mathematica 151, printed 25 October 1983, pp. 49-151, 103 pages; the queue\'s rank-65 record, its title truncated and its authors carrying the title\'s head word), the spends close on the held bytes (Lemma 2.22 once and Proposition 2.24 twice in Chapter 54\'s body; Theorem 4.9 in Paper 082\'s text; Lemma 2.37 in Paper 084\'s text), all four spent items standing in the held text at their cited numbers, and the full text held entire (the publisher\'s platform returned HTTP 403, recorded and not bypassed; the text fetched once from an institutional archive) -- forty-two declarations through the house pre-processor, forty-two pass, and twenty-nine hand checks beside them (the held-record hashes and sizes, the spent items at their lines, the queue record\'s fields, the citing contexts, the author forms on the flattened basis, the frontier\'s standings in the cited chapters\' own texts, the filing arithmetic); the proofs attributed, the check verifying the record of the claims and not the mathematics",\n'
    '    "1.1.1/1.1.1/113.1.6": "Paper 095 author check (charter rule 15): no phext tie and no use without naming found, by checks Emise ran at intake; one new name enters -- Wilfried Schmid, whose full name stood 0 times in the tracker before this filing and his surname 44, every standing a citation of this work or of his constructions; Henryk Hecht already standing, entered at Paper 089\'s check, his surname at 93 standings and his full name at 12; the system terms zero in the held text, its 34 sbor hits being the substrings of Osborne, the conjecture the paper proves; the open-record leg returning the mathematicians\' own record and nothing of either man in any tie to the system; the work itself already standing in the book as queue rank 65 out of the founding chapter\'s bibliography, spent by three chapters",\n'
    '    "1.1.1/1.1.1/112.1.3": "Paper 094 house check:',
    'evidence')

# 5. claim tighten, after the 112.1.6 entry's tail
rep('the open-record leg returning the system\'s own pages only; no web tie",',
    'the open-record leg returning the system\'s own pages only; no web tie",\n'
    '        "1.1.1/1.1.1/113.1.1": "Paper 095 (Hecht & Schmid 1983), Ch 113: the identification stands on the citing records entire ([HS83] in Chapter 54\'s bibliography and body -- Lemma 2.22 once, Proposition 2.24 twice -- in Paper 082\'s text for Theorem 4.9, its bibliography printing the DOI, and in Paper 084\'s text for Lemma 2.37), filed on the full text held entire: the publisher\'s platform returned HTTP 403, recorded and not bypassed, and the text was fetched once from an institutional archive",\n'
    '        "1.1.1/1.1.1/113.1.3": "the identification closes on three citing bibliographies and the work\'s own imprint; the spends close on the held bytes; all four spent items stand in the held text at their cited numbers; the full text is held entire; 42 harness declarations and 29 hand checks pass",\n'
    '        "1.1.1/1.1.1/113.1.6": "author check #103: NO EVIDENCE for Henryk Hecht and Wilfried Schmid -- Hecht already standing from Paper 089\'s check (surname 93 standings, full name 12); Schmid new by full name (0 standings; surname 44, all citations); the system terms zero in the held text, its 34 sbor hits all Osborne substrings; the open-record leg returning the mathematicians\' own record only; no web tie",',
    'tighten')

# 6. concept source branch
rep('    if scroll_no <= 1054:\n        return "Paper 094 (Wallach, \'Real Reductive Groups I\', 1988)"',
    '    if scroll_no <= 1064:\n        return "Paper 095 (Hecht & Schmid, \'Characters, asymptotics and n-homology of Harish-Chandra modules\', 1983)"',
    'concept_source')

P.write_text(src, encoding='utf-8')
print('extractor patched')
