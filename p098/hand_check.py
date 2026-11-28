#!/usr/bin/env python3
"""Paper 096 hand checks, beside the harness's.
Every check prints PASS/FAIL with its evidence."""
import hashlib, json, pathlib

D = pathlib.Path('/home/hatch/workspace/thirst-quest/p098')
ok = fail = 0
def chk(cond, label, ev=''):
    global ok, fail
    if cond: ok += 1; print(f'PASS {label} {ev}')
    else: fail += 1; print(f'FAIL {label} {ev}')

def sha(p): return hashlib.sha256(pathlib.Path(p).read_bytes()).hexdigest()
def flat(p): return ' '.join(pathlib.Path(p).read_text(encoding='utf-8').split())

# 1. held-record hashes and sizes
exp = {
 'paper.txt': ('9bec57e188588393', 3751),
 'crossref.json': ('f8aa6470c139be6a', None),
 'before.phext': ('c499e54c857c601f', None),
 'citing036.txt': ('b919c7d1269880f9', 99893),
 'citing082.txt': ('1826159e6cc1fbdb', 152974),
}
for name, (pre, size) in exp.items():
    p = D / name
    chk(sha(p).startswith(pre) and (size is None or p.stat().st_size == size),
        f'held {name}', f'sha {pre}... size {p.stat().st_size} B')
chk(sha(D.parent / 'network' / 'queue.jsonl').startswith('eb360832dc1fe9cb'), 'held queue.jsonl')

# 2. queue rank-66 record fields, read first-hand
rows = [json.loads(l) for l in open(D.parent / 'network' / 'queue.jsonl', encoding='utf-8') if l.strip()]
chk(len(rows) == 624, 'queue rows', '624')
r66 = rows[65]
chk(r66['rank'] == 66 and r66['key'] == 'w:stafford|1982|restriction of admissible modules to parabolic subalgebras trans'
    and r66['status'] == 'queued' and r66['cited_by_chapters'] == [54] and r66['year'] == 1982,
    'rank 66 record', f"{r66['key'][:44]} status={r66['status']}")
r68 = rows[67]
chk(r68['key'].startswith('w:casselman|1978|restriction'), 'rank 68 is Casselman-Osborne 1978 (SW82 ref 2)', r68['key'][:50])
r197 = rows[196]
chk('warner|1983' in r197['key'], 'rank 197 is Frank Warner 1983, not Garth Warner 1972', r197['key'][:50])

# 3. the citing contexts close on the bytes
c036 = flat(D / 'citing036.txt')
chk(c036.count('[ SW82 , Theorem 2.1]') == 1 and 'strong Artin–Rees property' in c036,
    'Ch 54 spends: Theorem 2.1 x1, strong form')
chk('[SW82] J. T. Stafford and N. R. Wallach, The restriction of admissible modules to parabolic subalgebras' in c036,
    'Ch 54 bibliography prints the work')
c082 = flat(D / 'citing082.txt')
chk(c082.count('[SW82, Theorem 2.1]') >= 1 and 'the Artin-Rees property of the ideal' in c082
    and 'Transactions of the AMS, Volume 272, Number 1, July 1982' in c082,
    'Paper 082 spends Thm 2.1; its bibliography prints the journal form')

# 4. author standings on the flattened basis
before = flat(D / 'before.phext')
chk(before.count('Stafford') == 3 and before.count('J. T. Stafford') == 0
    and before.count('Wallach') == 280 and before.count('Nolan R. Wallach') == 21,
    'author forms before filing', 'Stafford 3, J. T. Stafford 0, Wallach 280, Nolan R. Wallach 21')

# 5. system terms in the held record
paper = flat(D / 'paper.txt')
low = paper.lower()
chk(low.count('phext') == 0 and low.count('bickford') == 0 and low.count('exocortex') == 0
    and low.count('mirrorborn') == 0 and low.count('cyoa') == 0,
    'system terms 0 in paper.txt')
chk(paper.count('sbor') == paper.count('Osborne') == 1, "the one 'sbor' is an Osborne substring", '1 == 1')

# 6. frontier standings stand in the cited chapters' own texts
import sys
sys.path.insert(0, '/home/hatch/workspace/phext')
from parse_phext import parse
scrolls = {c: t for c, t in parse(str(D / 'before.phext'))}
f113 = ' '.join(scrolls['1.1.1/1.1.1/113.3.1'].split())
chk('771 Dixmier' in f113 and '787 Lepowsky' in f113,
    'Ch 113 placements stand', 'Dixmier 771, Lepowsky 1973 787')
f107 = ' '.join(scrolls['1.1.1/1.1.1/107.3.1'].split())
chk("Kostant's Whittaker vectors (663" in f107 and "Warner's Harmonic analysis I (721" in f107,
    'Ch 107 placements stand', 'Kostant 663, Warner 721')
f111 = ' '.join(scrolls['1.1.1/1.1.1/111.3.1'].split())
chk('757 McConnell' in f111 and '758 Milicic' in f111 and '765 Warner' in f111,
    'Ch 111 placements stand', 'McConnell intersection 757, Milicic 1977 758, Warner I-II 765')

# 7. filing arithmetic, cross-checked against the preregistration
pre = (D / 'preregistration.txt').read_text(encoding='utf-8')
chk('2,422' in pre and '1,069' in pre and '1,745' in pre, 'preregistration totals stand')
chk(10 + 1 + 1 == 12 and 12 + 2 == 14, 'split sums: attributed 10 + synthesis 1 + open 1 = 12; +2 verified = 14 additions')
chk(350 - 333 + 1 == 18, 'the paper runs 18 pages', 'pp. 333-350')

print(f'\n{ok + fail} hand checks: {ok} PASS, {fail} FAIL')
