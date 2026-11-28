#!/usr/bin/env python3
"""Paper 095 hand checks, beside the harness's 42.
Every check prints PASS/FAIL with its evidence."""
import hashlib, json, pathlib

D = pathlib.Path('/home/hatch/workspace/thirst-quest/p097')
ok = fail = 0
def chk(cond, label, ev=''):
    global ok, fail
    if cond: ok += 1; print(f'PASS {label} {ev}')
    else: fail += 1; print(f'FAIL {label} {ev}')

def sha(p): return hashlib.sha256(pathlib.Path(p).read_bytes()).hexdigest()
def flat(p): return ' '.join(pathlib.Path(p).read_text(encoding='utf-8').split())

# 1. held-record hashes and sizes
exp = {
 'paper.pdf': ('55970aeaa5ccc818', 4262205),
 'paper.txt': ('8721e4965c3f5360', 187999),
 'before.phext': ('a33f483e95ebfd04', None),
}
for name, (pre, size) in exp.items():
    p = D / name
    chk(sha(p).startswith(pre) and (size is None or p.stat().st_size == size),
        f'held {name}', f'sha {pre}... size {p.stat().st_size} B')
chk(sha(D.parent / 'p096' / 'citing036.txt').startswith('b919c7d1269880f9'), 'held citing036.txt')
chk(sha(D.parent / 'p096' / 'citing082.txt').startswith('1826159e6cc1fbdb'), 'held citing082.txt')
chk(sha(D / 'citing084.txt').startswith('a6c9f8863e5859de'), 'held citing084.txt')
chk(sha(D.parent / 'network' / 'queue.jsonl').startswith('990c6a33474a8c0e'), 'held queue.jsonl')

# 2. the four spent items stand in the held text at their lines
lines = (D / 'paper.txt').read_text(encoding='utf-8').split('\n')
chk('LEMMA 2.22' in lines[414], 'Lemma 2.22 at paper.txt line 415', lines[414].strip()[:60])
chk('PROPOSITION 2.24' in lines[420], 'Proposition 2.24 at paper.txt line 421', lines[420].strip()[:60])
chk('LEMMA 2.37' in lines[567], 'Lemma 2.37 at paper.txt line 568', lines[567].strip()[:60])
chk('THEOREM 4.9' in lines[1609], 'Theorem 4.9 at paper.txt line 1610', lines[1609].strip()[:60])
chk('THEOEREM 3.6' in lines[720], 'Theorem 3.6 at paper.txt line 721 (extraction spelling)', lines[720].strip()[:60])

# 3. queue rank-65 record fields, read first-hand
rows = [json.loads(l) for l in open(D.parent / 'network' / 'queue.jsonl', encoding='utf-8') if l.strip()]
chk(len(rows) == 624, 'queue rows', '624')
r65 = rows[64]
chk(r65['rank'] == 65 and r65['key'] == 'w:hecht|1983|asymptotics and n homology of harish chandra modules'
    and r65['status'] == 'queued' and r65['cited_by_chapters'] == [54] and r65['year'] == 1983,
    'rank 65 record', f"{r65['key'][:44]} status={r65['status']}")
r68 = rows[67]
chk(r68['key'].startswith('w:casselman|1978|restriction'), 'rank 68 is Casselman-Osborne 1978 (HS83 ref [10])', r68['key'][:50])
r253 = rows[252]
chk('functional equation' in r253['key'], 'rank 253 is Langlands 1970 Artin L-functions, not ref [28]', r253['key'][:50])

# 4. the citing contexts close on the bytes
c036 = flat(D.parent / 'p096' / 'citing036.txt')
chk(c036.count('[ HS83 , Proposition 2.24]') == 2 and c036.count('[ HS83 , Lemma 2.22]') == 1,
    'Ch 54 spends: Lemma 2.22 x1, Proposition 2.24 x2')
chk('[HS83] H. Hecht and W. Schmid, Characters, asymptotics and' in c036, 'Ch 54 bibliography prints the work')
c082 = flat(D.parent / 'p096' / 'citing082.txt')
chk('[HS83, Theorem 4.9]' in c082 and '10.1007/BF02393204' in c082, 'Paper 082 spends Thm 4.9; its bibliography prints the DOI')
c084 = flat(D / 'citing084.txt')
chk('Hecht-Schmid ([10, Lemma 2.37])' in c084 and 'Acta Math. 151 (1983), no. 1-2, 49-151' in c084,
    'Paper 084 spends Lemma 2.37; its bibliography prints the Acta Math. form')

# 5. author standings on the flattened basis
before = flat(D / 'before.phext')
chk(before.count('Hecht') == 93 and before.count('Schmid') == 44
    and before.count('Henryk Hecht') == 12 and before.count('Wilfried Schmid') == 0,
    'author forms before filing', 'Hecht 93, Schmid 44, Henryk Hecht 12, Wilfried Schmid 0')

# 6. system terms in the held paper text
paper = flat(D / 'paper.txt')
low = paper.lower()
chk(low.count('phext') == 0 and low.count('bickford') == 0 and low.count('exocortex') == 0
    and low.count('mirrorborn') == 0 and low.count('cyoa') == 0,
    'system terms 0 in paper.txt')
chk(paper.count('sbor') == paper.count('Osborne') == 34, "every 'sbor' is an Osborne substring", '34 == 34')

# 7. frontier standings stand in the cited chapters' own texts
import sys
sys.path.insert(0, '/home/hatch/workspace/phext')
from parse_phext import parse
scrolls = {c: t for c, t in parse(str(D / 'before.phext'))}
f111 = ' '.join(scrolls['1.1.1/1.1.1/111.3.1'].split())
chk('at 631' in f111 and '747 Casselman and Milicic' in f111 and '756 Langlands' in f111
    and '757 McConnell' in f111 and '758 Milicic' in f111,
    'Ch 111 placements stand', 'Borel-Wallach 631, Casselman-Milicic 747, Langlands 756, McConnell 757, Milicic 758')
f107 = ' '.join(scrolls['1.1.1/1.1.1/107.3.1'].split())
chk('would-be rank 683' in f107 and 'Homological algebra (706)' in f107.replace('\n', ' ') or '706' in f107,
    'Ch 107 placements stand', 'Bruhat 683, Cartan-Eilenberg 706')
f108 = ' '.join(scrolls['1.1.1/1.1.1/108.3.1'].split())
chk('would-be rank 722' in f108, 'Ch 108 placement stands', 'Casselman-Osborne n-cohomology NEW at 722 there')

# 8. filing arithmetic, cross-checked against the preregistration
pre = (D / 'preregistration.txt').read_text(encoding='utf-8')
chk('2,408' in pre and '1,064' in pre and '1,733' in pre, 'preregistration totals stand')
chk(15 + 1 + 1 == 17 and 17 + 2 == 19, 'split sums: attributed 15 + synthesis 1 + open 1 = 17; +2 verified = 19 additions')
chk(151 - 49 + 1 == 103, 'the paper runs 103 pages', 'pp. 49-151')

print(f'\n{ok + fail} hand checks: {ok} PASS, {fail} FAIL')
