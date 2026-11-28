#!/usr/bin/env python3
"""Paper 096 extractor patch: EXPECTED_SHA to the first
build, CHAPTER_SOURCE[114], OVERRIDES + evidence for
114.1.3 / 114.1.6, CLAIM_TIGHTEN entries, and the
concept_source branch bound. Mirror of p097's patch;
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
rep('EXPECTED_SHA = "531badc937ca837d3c45299fae78194039b62881bda2538b970f350d84d72036"',
    'EXPECTED_SHA = "cb5cbf04933ef03fdb24056bf6e2172d8563d736d886b8bd281a2f5812a6c2e2"',
    'sha')

# 2. chapter source
rep('    113: "Paper 095 (Hecht & Schmid, \'Characters, asymptotics and n-homology of Harish-Chandra modules\', Acta Mathematica 151 (1983), no. 1-2, 49-151)",',
    '    113: "Paper 095 (Hecht & Schmid, \'Characters, asymptotics and n-homology of Harish-Chandra modules\', Acta Mathematica 151 (1983), no. 1-2, 49-151)",\n'
    '    114: "Paper 096 (Stafford & Wallach, \'The restriction of admissible modules to parabolic subalgebras\', Transactions of the American Mathematical Society 272 (1982), no. 1, 333-350)",',
    'chapter_source')

# 3. overrides
rep('    "1.1.1/1.1.1/113.1.3": (',
    '    "1.1.1/1.1.1/114.1.3": (\n'
    '        "True", "verified",\n'
    '        "the identification closes on the citing records entire, the spends close on the held bytes, and the held record stands entire under the partial-text clause"\n'
    '    ),\n'
    '    "1.1.1/1.1.1/114.1.6": (\n'
    '        "True", "verified",\n'
    '        "Stafford new by full name and Wallach already standing from Papers 091 and 094; the held record and the tracker searched entire and the web searched for a tie and none found; the open-record leg returning the mathematicians\' own record only"\n'
    '    ),\n'
    '    "1.1.1/1.1.1/113.1.3": (',
    'overrides')

# 4. override evidence
rep('    "1.1.1/1.1.1/113.1.3": "Paper 095 house check:',
    '    "1.1.1/1.1.1/114.1.3": "Paper 096 house check: the identification closes on held records entire (Chapter 54\'s [SW82] bibliography form; Paper 082\'s bibliography printing \'Transactions of the AMS, Volume 272, Number 1, July 1982\'; the publisher\'s own article record and Crossref\'s record agreeing field for field; the queue\'s rank-66 record, its title truncated), the spends close on the held bytes (Theorem 2.1 once in each citing text, under the strong form in Chapter 54\'s body), and the held record stands entire under the partial-text clause (the publisher\'s PDF behind its connection-verification wall -- a verification page to the direct fetch, HTTP 403 to the reader, recorded and not bypassed; JSTOR\'s copy behind its client challenge; no author-posted copy and no arXiv form; the publisher\'s abstract and reference list held entire) -- forty-one declarations through the house pre-processor, forty-one pass, and twenty-two hand checks beside them (the held-record hashes and sizes, the queue record\'s fields, the citing contexts, the author forms on the flattened basis, the frontier\'s standings in the cited chapters\' own texts, the filing arithmetic); the proofs attributed, the check verifying the record of the claims and not the mathematics",\n'
    '    "1.1.1/1.1.1/114.1.6": "Paper 096 author check (charter rule 15): no phext tie and no use without naming found, by checks Emise ran at intake; one new name enters -- J. T. Stafford, whose full name stood 0 times in the tracker before this filing and his surname 3, every standing a pointer at this work; Nolan R. Wallach already standing, entered at Paper 091\'s check, his surname at 280 standings and his full name at 21; the system terms zero in the held record, its one sbor hit being the substring of Osborne, in the second reference\'s author line; the open-record leg returning the mathematicians\' own record and namesakes only; the work itself already standing in the book as queue rank 66 out of the founding chapter\'s bibliography, spent by two chapters",\n'
    '    "1.1.1/1.1.1/113.1.3": "Paper 095 house check:',
    'evidence')

# 5. claim tighten, after the 113.1.6 entry's tail
rep('the open-record leg returning the mathematicians\' own record only; no web tie",',
    'the open-record leg returning the mathematicians\' own record only; no web tie",\n'
    '        "1.1.1/1.1.1/114.1.1": "Paper 096 (Stafford & Wallach 1982), Ch 114: the identification stands on the citing records entire ([SW82] in Chapter 54\'s bibliography and body, Theorem 2.1 once, and in Paper 082\'s text and bibliography, Theorem 2.1 once), filed under the partial-text clause on the held record entire: the publisher\'s PDF behind its connection-verification wall (a verification page to the direct fetch, HTTP 403 to the reader, recorded and not bypassed), JSTOR\'s copy behind its client challenge, no author-posted copy and no arXiv form; the publisher\'s abstract and reference list held entire",\n'
    '        "1.1.1/1.1.1/114.1.3": "the identification closes on two citing records, the publisher\'s record and Crossref\'s; the spends close on the held bytes; the held record stands entire under the partial-text clause; 41 harness declarations and 22 hand checks pass",\n'
    '        "1.1.1/1.1.1/114.1.6": "author check #104: NO EVIDENCE in split shape -- Stafford new by full name (0 standings; surname 3, all pointers at this work); Wallach already standing from Paper 091\'s check (surname 280 standings; full name 21); the system terms zero in the held record, its one sbor hit the substring of Osborne; the open-record leg returning the mathematicians\' own record and namesakes only; no web tie",',
    'tighten')

# 6. concept source branch
rep('    if scroll_no <= 1064:\n        return "Paper 095 (Hecht & Schmid, \'Characters, asymptotics and n-homology of Harish-Chandra modules\', 1983)"',
    '    if scroll_no <= 1069:\n        return "Paper 096 (Stafford & Wallach, \'The restriction of admissible modules to parabolic subalgebras\', 1982)"',
    'concept_source')

P.write_text(src, encoding='utf-8')
print('extractor patched')
