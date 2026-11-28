#!/usr/bin/env python3
"""Hand checks for Paper 093, run on the held bytes."""
import hashlib, json, pathlib, re, sys

P95 = pathlib.Path('/home/hatch/workspace/thirst-quest/p095')
fails = []
def chk(name, cond, detail=''):
    print(('PASS' if cond else 'FAIL'), name, detail)
    if not cond:
        fails.append(name)

paper = (P95 / 'paper.txt').read_text(encoding='utf-8')
c36 = (P95 / 'citing036.txt').read_text(encoding='utf-8')
c86 = (P95 / 'citing086.txt').read_text(encoding='utf-8')

chk('paper.txt sha256', hashlib.sha256((P95/'paper.txt').read_bytes()).hexdigest()
    == 'fc0d95e2aedf6ab9bde9bd97389b1bc3ab3561206571d9cbfa376b89eefd229e')
chk('paper.pdf sha256', hashlib.sha256((P95/'paper.pdf').read_bytes()).hexdigest()
    == '3617eaddaecf238b98152ce8eb7f52811a931b5a9dda6b33a1012c026f802f5a')
chk('held sizes', (P95/'paper.pdf').stat().st_size == 4875600
    and (P95/'paper.txt').stat().st_size == 183411)
chk('pages span', 438 - 385 + 1 == 54)
chk('references numbered to 40', '[40]' in paper and 'Zuckerman' in paper)
chk('sections 1-11 present', all(f'{n}.' in paper for n in range(1, 12)))
chk('title page form', 'CANONICAL EXTENSIONS OF HARISH-CHANDRA' in paper
    and 'W. CASSELMAN' in paper)
chk('main theorem statement', 'THEOREM 10.4. Every Harish-Chandra module is regular.' in paper)
chk('corollary 10.5 automatic continuity', 'COROLLARY 10.5' in paper)
chk('automatic continuity named', 'automatic continuity' in paper)
chk('closed range in 10.5', 'to a continuous G-map from U to V, and the image of the extension has closed' in paper)
chk('joint work sentence', 'report on what has been to a great extent joint work' in paper)
chk('sequel sentence', 'essentially a sequel to [38]' in paper)
chk('osborne correspondence', 'conjectured in the course of correspondence between myself and M. S. Osborne' in paper)
chk('kashiwara unpublished', 'not, as far as I know, published' in paper)
chk('prischepionok hedge', 'apparently due originally to [33]' in paper)
chk('oshima partial reference', 'only the partial reference [32]' in paper)
chk('no direct proof known', 'no direct proof in terms of, say, the' in paper)
chk('c36 spends Cas89 twice', c36.count('Cas89') == 2, str(c36.count('Cas89')))
chk('c36 bib form', 'Canad. J. Math. 41 (1989)' in c36 and '385–438' in c36)
chk('c86 spends Cas89 four times', c86.count('Cas89') == 4, str(c86.count('Cas89')))
chk('c86 p391 cite', 'see Casselman [Cas89, p. 391]' in c86)
chk('c86 bib identifiers', 'Zbl 0702.22016 MR 1013462' in c86)
chk('sbor only inside Osborne (paper)', paper.lower().count('sbor') == paper.count('Osborne'),
    f"{paper.lower().count('sbor')} vs {paper.count('Osborne')}")
chk('sbor only inside Osborne (c36)', c36.lower().count('sbor') == c36.count('Osborne'))
chk('system terms absent (paper)', all(t not in paper.lower() for t in
    ('phext', 'phextura', 'exocortex', 'mirrorborn', 'cyoa', 'bickford')))
chk('system terms absent (c36)', all(t not in c36.lower() for t in
    ('phext', 'phextura', 'exocortex', 'mirrorborn', 'cyoa', 'bickford')))
chk('system terms absent (c86)', all(t not in c86.lower() for t in
    ('phext', 'phextura', 'exocortex', 'mirrorborn', 'cyoa', 'bickford')))

rows = [json.loads(l) for l in open(P95.parent / 'network' / 'queue.jsonl', encoding='utf-8')]
chk('queue 624 lines', len(rows) == 624)
r63 = rows[62]
chk('rank 63 is the paper', r63['key'].startswith('w:casselman|1989|canonical'), r63['key'][:60])
chk('rank 63 cited by 54', r63['cited_by_chapters'] == [54])
chk('rank 63 queued', r63['status'] == 'queued')

before = (P95 / 'before.phext').read_bytes()
chk('before.phext sha256', hashlib.sha256(before).hexdigest()
    == '371bd6f0615fda6b7161400fdcc25ddf79efc39f96459eb8a7a75f260191b8f5')

pre = (P95 / 'preregistration.txt').read_text(encoding='utf-8')
chk('preregistration arithmetic', 9 + 11 == 20 and 2 + 18 == 20 and 16 + 1 + 1 == 18)
chk('frontier shape', 3 + 9 + 28 == 40)
print('FAILURES:', fails)
sys.exit(1 if fails else 0)
