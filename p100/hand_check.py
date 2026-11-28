#!/usr/bin/env python3
"""Paper 098 hand checks, beside the harness's.
Every check prints PASS/FAIL with its evidence."""
import hashlib, json, pathlib, sys

D = pathlib.Path('/home/hatch/workspace/thirst-quest/p100')
ok = fail = 0
def chk(cond, label, ev=''):
    global ok, fail
    if cond: ok += 1; print(f'PASS {label} {ev}')
    else: fail += 1; print(f'FAIL {label} {ev}')

def sha(p): return hashlib.sha256(pathlib.Path(p).read_bytes()).hexdigest()
def flat(p): return ' '.join(pathlib.Path(p).read_text(encoding='utf-8').split())

# 1. held-record hashes and sizes
exp = {
 'paper.txt': ('905bda699128d513', 2759),
 'citing036.txt': ('b919c7d1269880f9', 99893),
 'citing082.txt': ('1826159e6cc1fbdb', 152974),
 'citing095.txt': ('8721e4965c3f536', 187999),
 'casselman-pubs.html': ('c8682fd08d777e88', 9752),
 'crossref.json': ('69ff1cb597b0301e', 1414),
 'before.phext': ('0cde16061189ca4b', None),
}
for name, (pre, size) in exp.items():
    p = D / name
    chk(sha(p).startswith(pre) and (size is None or p.stat().st_size == size),
        f'held {name}', f'sha {pre}... size {p.stat().st_size} B')
chk(sha(D.parent / 'network' / 'queue.jsonl').startswith('2899bfb01bed38ae'),
    'held queue.jsonl')

# 2. queue rank-68 record fields, read first-hand
rows = [json.loads(l) for l in open(D.parent / 'network' / 'queue.jsonl', encoding='utf-8') if l.strip()]
chk(len(rows) == 624, 'queue rows', '624')
r68 = rows[67]
chk(r68['rank'] == 68 and r68['key'] == 'w:casselman|1978|restriction of admissible representations to n math'
    and r68['status'] == 'queued' and r68['cited_by_chapters'] == [54] and r68['year'] == 1978
    and r68['authors'] == 'W. Casselman, M. S. Osborne',
    'rank 68 record', f"{r68['key'][:44]} status={r68['status']}")
r67 = rows[66]
chk(r67['status'] == 'filed' and 'st\u0103sescu' in r67['key'],
    'rank 67 is Nastasescu & Van Oystaeyen, filed (the sentence-mate)', r67['key'][:50])
r69 = rows[68]
chk(r69['key'].startswith('w:borel|1965'), 'rank 69 is Borel & Tits 1965 (next)', r69['key'][:50])

# 3. the citing contexts close on the bytes
c036, c082, c095 = flat(D / 'citing036.txt'), flat(D / 'citing082.txt'), flat(D / 'citing095.txt')
chk(c036.count('CO78') == 2 and '[ HS83 , Lemma 2.22]' in c036,
    'Ch 54: CO78 x2 (bibliography + the one spend, joint with HS83 Lemma 2.22)')
chk(c082.count('CO78') == 3 and 'It follows from [CO78, Corollary 1.2] that' in c082
    and '(see [McC67, Ca78, CO78, SW82])' in c082,
    'Paper 082: CO78 x3 (Lemma 14.1 source line, Corollary 1.2 spend, bibliography)')
chk(c095.count('CO78') == 0
    and 'LEMMA 2.22 (Casselman-Osborne [I0]). Every Harish-Chandra module V is finitely generated over U(nm).' in c095
    and 'COROLLARY 2.23. Every Harish-Chandra module V is finitely generated over' in c095,
    'Paper 095: the work cited as [10], its result quoted as Lemma 2.22, Cor 2.23 drawn')

# 4. author standings on the flattened basis, and where they stand
before = flat(D / 'before.phext')
chk(before.count('Osborne') == 81 and before.count('M. Scott Osborne') == 0
    and before.count('Scott Osborne') == 0 and before.count('M. S. Osborne') == 2
    and before.count('William Casselman') == 12 and before.count('W. Casselman') == 31
    and before.count('Casselman') == 508,
    'author forms before filing',
    'Osborne 81, full name 0, initials form 2; William Casselman 12, surname 508')
sys.path.insert(0, '/home/hatch/workspace/phext')
from parse_phext import parse
scrolls = {c: t for c, t in parse(str(D / 'before.phext'))}
holders = sorted(c for c, t in scrolls.items() if 'M. S. Osborne' in t)
chk(holders == ['1.1.1/1.1.1/1.2.1040', '1.1.1/1.1.1/108.3.1'],
    'the 2 initials-form standings: the history note and Paper 090 references', ', '.join(h[-9:] for h in holders))
chk('PAPER 098' not in scrolls['1.1.1/1.1.1/1.5.6'] and 'M. Scott Osborne' not in scrolls['1.1.1/1.1.1/1.5.6'],
    'Osborne not yet a researcher entry at 1.5.6')

# 5. system terms in the held record
paper = flat(D / 'paper.txt').lower()
chk(paper.count('phext') == 0 and paper.count('bickford') == 0 and paper.count('exocortex') == 0
    and paper.count('mirrorborn') == 0 and paper.count('cyoa') == 0
    and paper.count('sbor') == 9 and paper.count('osborne') == 9,
    'system terms 0 in paper.txt; its 9 sbor hits are exactly its 9 Osborne')

# 6. Crossref's record, parsed
cr = json.loads((D / 'crossref.json').read_text(encoding='utf-8'))['message']['items'][0]
chk(cr['DOI'] == '10.1007/bf01405350' and cr['volume'] == '233' and cr['issue'] == '3'
    and cr['page'] == '193-198' and cr['author'][0]['given'] == 'William'
    and cr['author'][1]['given'] == 'M. Scott' and cr['author'][1]['family'] == 'Osborne',
    'Crossref: DOI, vol 233 no 3 pp 193-198, William Casselman & M. Scott Osborne')

# 7. the namesakes kept apart on the bytes
chk('Asymptotic behavior of matrix coefficients' in c082 and 'Milicic' in c082,
    'Paper 082 bibliography carries the Casselman-Milicic paper as its own entry, apart from CO78')
chk('n-cohomology of representations with an infinitesimal character' in c095
    or 'n-cohomology of representations with infinitesimal character' in c095,
    'Paper 095 bibliography carries the 1975 n-cohomology companion beside [10]')

print(f'\n{ok} PASS, {fail} FAIL')
sys.exit(1 if fail else 0)
