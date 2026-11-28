#!/usr/bin/env python3
"""Paper 092 extractor patch: EXPECTED_SHA to the first
build, CHAPTER_SOURCE[110], OVERRIDES + evidence for
110.1.3 / 110.1.6, CLAIM_TIGHTEN entries, and the
concept_source branch bound. Mirror of p093's patch;
every substitution asserted to occur exactly once."""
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
rep('EXPECTED_SHA = "11beda41b4a75d26e2689629ffc97a82db87cd0f988f1214e57945e999e3b1b6"',
    'EXPECTED_SHA = "001e8c51482c6815ceeeb9d9aaf9bfd42b73c7c76ad80caeaa8080b4fb8c25f0"',
    'sha')

# 2. chapter source
rep('    109: "Paper 091 (Wallach, \'Real Reductive Groups II\', Pure and Applied Mathematics 132-II, Academic Press (1992))",',
    '    109: "Paper 091 (Wallach, \'Real Reductive Groups II\', Pure and Applied Mathematics 132-II, Academic Press (1992))",\n'
    '    110: "Paper 092 (Corwin & Greenleaf, \'Representations of Nilpotent Lie Groups and Their Applications. Part I: Basic Theory and Examples\', Cambridge Studies in Advanced Mathematics 18, Cambridge University Press (1990))",',
    'chapter_source')

# 3. overrides
rep('    "1.1.1/1.1.1/109.1.3": (',
    '    "1.1.1/1.1.1/110.1.3": (\n'
    '        "True", "verified",\n'
    '        "the identification closes on the citing witnesses entire, the spends close by theorem number and section, and the book\'s record closes entire, recomputed by Emise"\n'
    '    ),\n'
    '    "1.1.1/1.1.1/110.1.6": (\n'
    '        "True", "verified",\n'
    '        "the namesake separated on the bytes first; the authors\' full names standing nowhere in the tracker before this filing, their initials forms once each at Chapter 104\'s frontier entry for this work; the citing texts and the web searched for a tie and none found"\n'
    '    ),\n'
    '    "1.1.1/1.1.1/109.1.3": (',
    'overrides')

# 4. override evidence
rep('    "1.1.1/1.1.1/109.1.3": "Paper 091 house check:',
    '    "1.1.1/1.1.1/110.1.3": "Paper 092 house check: the identification closes on the citing witnesses entire (Chapter 54\'s [CG90] bibliography form; Paper 086\'s [CG90] entry with Zbl 0704.22007 and MR 1070979; the series list of Cambridge Studies in Advanced Mathematics; the queue\'s rank-62 record), the spends close by theorem number and section (Theorem 1.1.13(a) and Proposition 1.2.8 in Chapter 54\'s body; section 1.2 in Paper 086\'s body and its Appendix A.3), the publisher\'s description stands verbatim in the held record, the structural witnesses close (Chu\'s dissertation on Example 4.3.14; the multiplicity function under the authors\' joint name), and the designed items stand filed (the \'Laurence\' minority form; viii + 269 = 277 against the 275-page count; the description\'s 1958 against the statement of 1962) -- thirty-one declarations through the house pre-processor, thirty-one pass, and thirty-three hand checks beside them (the held-record hashes, the queue record\'s fields, the author standings, the citing standings, the filing arithmetic); the proofs attributed, the check verifying the record of the claims and not the mathematics",\n'
    '    "1.1.1/1.1.1/110.1.6": "Paper 092 author check (charter rule 15): no phext tie and no use without naming found, by checks Emise ran at intake; the check records standings and adds none -- the namesake separated first (of the surname Corwin\'s ten standings in the tracker, six are the Chabauty-Kim author\'s line and four this work\'s); Lawrence J. Corwin and Frederick P. Greenleaf both new to the book by full name (zero standings each; the initials forms once each at Chapter 104\'s frontier entry for this work), two researchers entered at 1.5.6 and none drawn; the work itself already standing in the book as queue rank 62 out of the founding chapter\'s bibliography, spent by two chapters",\n'
    '    "1.1.1/1.1.1/109.1.3": "Paper 091 house check:',
    'evidence')

# 5. claim tighten, after the 109.1.6 entry's tail
rep('the web searched for this check, the author by name with the system\'s terms -- no tie)",',
    'the web searched for this check, the author by name with the system\'s terms -- no tie)",\n'
    '        "1.1.1/1.1.1/110.1.1": "Paper 092 (Corwin & Greenleaf 1990), Ch 110: the identification stands on the citing records entire ([CG90] in Chapter 54\'s bibliography and body -- Theorem 1.1.13(a), Proposition 1.2.8 -- and in Paper 086\'s text, its section 1.2 spent for the polynomial ring), filed on a partial text: the publisher\'s description and the book\'s record held entire, the book\'s body not publicly readable",\n'
    '        "1.1.1/1.1.1/110.1.3": "the identification closes on four agreeing witnesses; the spends close by theorem number and section; the book\'s record closes entire; designed items filed as they stand (\'Laurence\' against \'Lawrence\'; viii + 269 = 277 against the 275-page count; the description\'s 1958 against the statement of 1962); 31 harness declarations and 33 hand checks pass",\n'
    '        "1.1.1/1.1.1/110.1.6": "author check #100: NO EVIDENCE for Lawrence J. Corwin and for Frederick P. Greenleaf -- the namesake separated on the bytes first (six of the surname\'s ten standings are the Chabauty-Kim Corwin\'s); full names zero standings, initials forms one each at Chapter 104\'s frontier; no web tie",',
    'tighten')

# 6. concept source branch
rep('    if scroll_no <= 1025:\n        return "Paper 091 (Wallach, \'Real Reductive Groups II\', Pure and Applied Mathematics 132-II, Academic Press (1992))"',
    '    if scroll_no <= 1033:\n        return "Paper 092 (Corwin & Greenleaf, \'Representations of Nilpotent Lie Groups and Their Applications\', 1990)"',
    'concept_source')

P.write_text(src, encoding='utf-8')
print('extractor patched')
