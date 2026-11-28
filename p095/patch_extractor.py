#!/usr/bin/env python3
"""Paper 093 extractor patch: EXPECTED_SHA to the first
build, CHAPTER_SOURCE[111], OVERRIDES + evidence for
111.1.3 / 111.1.6, CLAIM_TIGHTEN entries, and the
concept_source branch bound. Mirror of p094's patch;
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
rep('EXPECTED_SHA = "17ec69e83bdb026b5810b589e360b7d29d90c2ec61369327f4e0248caf4c6232"',
    'EXPECTED_SHA = "b6a08a73b41fe6d5c6f5b41a6c65d0ff49ba325d3d1c6f9edd622ea2fd9a096b"',
    'sha')

# 2. chapter source
rep('    110: "Paper 092 (Corwin & Greenleaf, \'Representations of Nilpotent Lie Groups and Their Applications. Part I: Basic Theory and Examples\', Cambridge Studies in Advanced Mathematics 18, Cambridge University Press (1990))",',
    '    110: "Paper 092 (Corwin & Greenleaf, \'Representations of Nilpotent Lie Groups and Their Applications. Part I: Basic Theory and Examples\', Cambridge Studies in Advanced Mathematics 18, Cambridge University Press (1990))",\n'
    '    111: "Paper 093 (Casselman, \'Canonical extensions of Harish-Chandra modules to representations of G\', Canadian Journal of Mathematics 41 (1989), no. 3, 385-438)",',
    'chapter_source')

# 3. overrides
rep('    "1.1.1/1.1.1/110.1.3": (',
    '    "1.1.1/1.1.1/111.1.3": (\n'
    '        "True", "verified",\n'
    '        "the identification closes on the citing records entire, the spends close on the held bytes, and the theorem stands in the held text in its stated form, recomputed by Emise"\n'
    '    ),\n'
    '    "1.1.1/1.1.1/111.1.6": (\n'
    '        "True", "verified",\n'
    '        "the author already standing in the book from Paper 089\'s check; the citing texts searched entire and the web searched for a tie and none found; the namesakes of the open-record leg separated on the record"\n'
    '    ),\n'
    '    "1.1.1/1.1.1/110.1.3": (',
    'overrides')

# 4. override evidence
rep('    "1.1.1/1.1.1/110.1.3": "Paper 092 house check:',
    '    "1.1.1/1.1.1/111.1.3": "Paper 093 house check: the identification closes on the citing records entire (Chapter 54\'s [Cas89] bibliography form; Paper 086\'s [Cas89] entry with Zbl 0702.22016 and MR 1013462; the held paper\'s own title page in the journal\'s form, received March 3, 1988; the queue\'s rank-63 record), the spends close on the held bytes (the globalization spend in Chapter 54\'s body, jointly with the Wallach book; the p. 391 spend and the principal-series spend in Paper 086\'s body), the page span closes (438 - 385 + 1 = 54, the held PDF\'s count), the theorem stands in the text in its stated form (Theorem 10.4; Corollary 10.5 carrying the extension and the closed range), and the paper\'s own framing stands as filed (the joint-work sentence, the sequel sentence, the Osborne correspondence, the unpublished Kashiwara proof, the Prischepionok hedge, the Oshima partial reference, the admission that no direct proof is known) -- thirty declarations through the house pre-processor, thirty pass, and thirty-five hand checks beside them (the held-record hashes and sizes, the queue record\'s fields, the author standings, the citing standings, the frontier\'s shape, the filing arithmetic); the proofs attributed, the check verifying the record of the claims and not the mathematics",\n'
    '    "1.1.1/1.1.1/111.1.6": "Paper 093 author check (charter rule 15): no phext tie and no use without naming found, by checks Emise ran at intake; the check records a standing and adds none -- the author entered at Paper 089\'s check as first author of Casselman, Hecht and Milicic (2000); the surname standing 384 times in the tracker before this filing, the full name 5 times, the initials form 21, the familiar form zero; the system terms zero in all three held texts, the three sbor hits in the paper being the substrings of Osborne; the open-record leg returning namesakes only; the work itself already standing in the book as queue rank 63 out of the founding chapter\'s bibliography, spent by two chapters",\n'
    '    "1.1.1/1.1.1/110.1.3": "Paper 092 house check:',
    'evidence')

# 5. claim tighten, after the 110.1.6 entry's tail
rep('initials forms one each at Chapter 104\'s frontier; no web tie",',
    'initials forms one each at Chapter 104\'s frontier; no web tie",\n'
    '        "1.1.1/1.1.1/111.1.1": "Paper 093 (Casselman 1989), Ch 111: the identification stands on the citing records entire ([Cas89] in Chapter 54\'s bibliography and body -- the Casselman-Wallach globalization theorem, spent jointly with the Wallach book -- and in Paper 086\'s text, its p. 391 citation spent for the ground class), filed on the full text: the published paper entire, held from the publisher\'s own service",\n'
    '        "1.1.1/1.1.1/111.1.3": "the identification closes on four agreeing witnesses; the spends close on the held bytes; the page span closes at 54; the theorem stands in the text in its stated form; the paper\'s own framing verified fragment by fragment; 30 harness declarations and 35 hand checks pass",\n'
    '        "1.1.1/1.1.1/111.1.6": "author check #101: NO EVIDENCE for William Casselman -- the author already standing in the book from Paper 089\'s check; the surname 384 standings before this filing, the full name 5, the initials form 21; the system terms zero in all three held texts; the open-record leg returning namesakes only; no web tie",',
    'tighten')

# 6. concept source branch
rep('    if scroll_no <= 1033:\n        return "Paper 092 (Corwin & Greenleaf, \'Representations of Nilpotent Lie Groups and Their Applications\', 1990)"',
    '    if scroll_no <= 1044:\n        return "Paper 093 (Casselman, \'Canonical extensions of Harish-Chandra modules to representations of G\', 1989)"',
    'concept_source')

P.write_text(src, encoding='utf-8')
print('extractor patched')
