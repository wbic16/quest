#!/usr/bin/env python3
"""Paper 094 extractor patch: EXPECTED_SHA to the first
build, CHAPTER_SOURCE[112], OVERRIDES + evidence for
112.1.3 / 112.1.6, CLAIM_TIGHTEN entries, and the
concept_source branch bound. Mirror of p095's patch;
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
rep('EXPECTED_SHA = "b6a08a73b41fe6d5c6f5b41a6c65d0ff49ba325d3d1c6f9edd622ea2fd9a096b"',
    'EXPECTED_SHA = "8c0f5c81dee4b535991f53acff115a81b9a4e3612edbdaa002310ec33cc1b97e"',
    'sha')

# 2. chapter source
rep('    111: "Paper 093 (Casselman, \'Canonical extensions of Harish-Chandra modules to representations of G\', Canadian Journal of Mathematics 41 (1989), no. 3, 385-438)",',
    '    111: "Paper 093 (Casselman, \'Canonical extensions of Harish-Chandra modules to representations of G\', Canadian Journal of Mathematics 41 (1989), no. 3, 385-438)",\n'
    '    112: "Paper 094 (Wallach, \'Real Reductive Groups I\', Pure and Applied Mathematics 132, Academic Press (1988))",',
    'chapter_source')

# 3. overrides
rep('    "1.1.1/1.1.1/111.1.3": (',
    '    "1.1.1/1.1.1/112.1.3": (\n'
    '        "True", "verified",\n'
    '        "the identification closes on the citing records entire, the spends close on the held bytes, both ISBN check digits recompute to their printed values, and the partial-text scope stands as filed at the chapter\'s head"\n'
    '    ),\n'
    '    "1.1.1/1.1.1/112.1.6": (\n'
    '        "True", "verified",\n'
    '        "the author already standing in the book from Paper 091\'s check; the citing texts searched entire and the web searched for a tie and none found; the open-record leg returning the system\'s own pages and nothing of the mathematician"\n'
    '    ),\n'
    '    "1.1.1/1.1.1/111.1.3": (',
    'overrides')

# 4. override evidence
rep('    "1.1.1/1.1.1/111.1.3": "Paper 093 house check:',
    '    "1.1.1/1.1.1/112.1.3": "Paper 094 house check: the identification closes on held records entire (Chapter 54\'s [Wal88] bibliography form; Paper 086\'s [Wal88] entry with Zbl 0666.22002 and MR 0929683; the book\'s own title page in the held front matter; the catalogue witnesses on ISBN 0-12-732960-9, xix + 412 pages, March 1988; the queue\'s rank-64 record), both ISBN check digits recompute to their printed values, the spends close on the held bytes (Proposition 4.2.3 in Chapter 54\'s Theorem 5.1 proof, spent jointly with the Hecht-Taylor remark\'s Proposition 3; Section 2.A.2 and Chapter 4 in Paper 082\'s text; the four duality properties in Paper 086\'s Proposition 7.2; the definition, the norm at 2.A.2.2, the Banach comparison, and the Langlands decomposition in the author\'s exposition), Xiao\'s text cites neither volume (its sixteen-entry bibliography holds no Wallach entry), and the partial-text scope stands as filed (the body not publicly readable in any sanctioned form; the front matter and contents entire, the catalogue record, the published review, the author\'s exposition, and the three citing records held) -- thirty-seven declarations through the house pre-processor, thirty-seven pass, and twenty-five hand checks beside them (the held-record hashes and sizes, the queue record\'s fields, the author standings, the citing standings, the frontier\'s shape, the filing arithmetic); the proofs attributed, the check verifying the record of the claims and not the mathematics",\n'
    '    "1.1.1/1.1.1/112.1.6": "Paper 094 author check (charter rule 15): no phext tie and no use without naming found, by checks Emise ran at intake; the check records a standing and adds none -- the author entered at Paper 091\'s check as author of Real Reductive Groups II; the surname standing 237 times in the tracker before this filing, the full name 6 times, the middle-initial form 10, the initials form 12; the system terms zero in all six held texts, the four sbor hits being the substrings of Osborne (one of them this book\'s own contents, at section 3.7, \'A Lemma of Osborne\'); the open-record leg returning the system\'s own pages and nothing of the mathematician; the work itself already standing in the book as queue rank 64 out of the founding chapter\'s bibliography, spent by three chapters",\n'
    '    "1.1.1/1.1.1/111.1.3": "Paper 093 house check:',
    'evidence')

# 5. claim tighten, after the 111.1.6 entry's tail
rep('the open-record leg returning namesakes only; no web tie",',
    'the open-record leg returning namesakes only; no web tie",\n'
    '        "1.1.1/1.1.1/112.1.1": "Paper 094 (Wallach 1988), Ch 112: the identification stands on the citing records entire ([Wal88] in Chapter 54\'s bibliography and body -- Proposition 4.2.3, spent in its Theorem 5.1 proof jointly with the Hecht-Taylor remark -- in Paper 082\'s text at Section 2.A.2 and Chapter 4, and in Paper 086\'s text for its Proposition 7.2\'s four properties), filed on a partial text: the book\'s printed front matter and contents entire, its catalogue record, its published review, the author\'s own exposition, and the three citing records; the body is not publicly readable",\n'
    '        "1.1.1/1.1.1/112.1.3": "the identification closes on five agreeing witnesses; both ISBN check digits recompute; the spends close on the held bytes; Xiao\'s text cites neither volume; the partial-text scope stands as filed; 37 harness declarations and 25 hand checks pass",\n'
    '        "1.1.1/1.1.1/112.1.6": "author check #102: NO EVIDENCE for Nolan R. Wallach -- the author already standing in the book from Paper 091\'s check; the surname 237 standings before this filing, the full name 6, the middle-initial form 10, the initials form 12; the system terms zero in all six held texts; the open-record leg returning the system\'s own pages only; no web tie",',
    'tighten')

# 6. concept source branch
rep('    if scroll_no <= 1044:\n        return "Paper 093 (Casselman, \'Canonical extensions of Harish-Chandra modules to representations of G\', 1989)"',
    '    if scroll_no <= 1054:\n        return "Paper 094 (Wallach, \'Real Reductive Groups I\', 1988)"',
    'concept_source')

P.write_text(src, encoding='utf-8')
print('extractor patched')
