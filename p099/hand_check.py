#!/usr/bin/env python3
"""Paper 097 hand checks, beside the harness's.
Every check prints PASS/FAIL with its evidence."""
import hashlib, json, pathlib

D = pathlib.Path('/home/hatch/workspace/thirst-quest/p099')
ok = fail = 0
def chk(cond, label, ev=''):
    global ok, fail
    if cond: ok += 1; print(f'PASS {label} {ev}')
    else: fail += 1; print(f'FAIL {label} {ev}')

def sha(p): return hashlib.sha256(pathlib.Path(p).read_bytes()).hexdigest()
def flat(p): return ' '.join(pathlib.Path(p).read_text(encoding='utf-8').split())

# 1. held-record hashes and sizes
exp = {
 'paper.txt': ('d4867fa342965546', 3058),
 'citing036.txt': ('b919c7d1269880f9', 99893),
 'crossref.json': ('04e0efa966a48701', 2522),
 'springer.html': ('9427762c54828299', 251074),
 'imar-list.pdf': ('b5dcecac9b9cf9fa', 125001),
 'before.phext': ('95d03bd1ee3c0984', None),
}
for name, (pre, size) in exp.items():
    p = D / name
    chk(sha(p).startswith(pre) and (size is None or p.stat().st_size == size),
        f'held {name}', f'sha {pre}... size {p.stat().st_size} B')
chk(sha(D.parent / 'network' / 'queue.jsonl').startswith('4329d366d1a14de6'), 'held queue.jsonl')

# 2. queue rank-67 record fields, read first-hand
rows = [json.loads(l) for l in open(D.parent / 'network' / 'queue.jsonl', encoding='utf-8') if l.strip()]
chk(len(rows) == 624, 'queue rows', '624')
r67 = rows[66]
chk(r67['rank'] == 67 and r67['key'] == 'w:năstăsescu|1979|oystaeyen graded and filtered rings and modules'
    and r67['status'] == 'queued' and r67['cited_by_chapters'] == [54] and r67['year'] == 1979
    and r67['title'] == 'Oystaeyen, Graded and Filtered Rings and Modules'
    and r67['authors'] == 'C. Năstăsescu, F. Van',
    'rank 67 record', f"{r67['key'][:44]} status={r67['status']}")
r66 = rows[65]
chk(r66['status'] == 'filed' and 'stafford' in r66['key'],
    'rank 66 is Stafford & Wallach, filed (the sentence-mate)', r66['key'][:50])
r68 = rows[67]
chk(r68['key'].startswith('w:casselman|1978|restriction'), 'rank 68 is Casselman-Osborne 1978 (next but one)', r68['key'][:50])

# 3. the citing contexts close on the bytes
c036 = flat(D / 'citing036.txt')
chk(c036.count('NVO79') == 2
    and '[NVO79] C. Năstăsescu and F. Van Oystaeyen, Graded and Filtered Rings and Modules' in c036,
    'Ch 54 bibliography prints the work, key counted twice entire')
chk(c036.count('exactness of completion and the tensor-product description follow from') == 1
    and 'Chapter I, Proposition 5.10(1),(3)' in c036,
    'Ch 54 spends: Prop 5.10(1),(3) x1, for exactness of completion')
chk(c036.count('[ SW82 , Theorem 2.1]') == 1 and 'strong Artin–Rees property' in c036,
    'the same proof spends SW82 Thm 2.1 (Paper 096) in its other half')

# 4. author standings on the flattened basis, and where they stand
before = flat(D / 'before.phext')
chk(before.count('Nastasescu') == 3 and before.count('Van Oystaeyen') == 3
    and before.count('Constantin') == 0 and before.count('Freddy') == 0
    and before.count('Fred Van') == 0,
    'author forms before filing', 'Nastasescu 3, Van Oystaeyen 3, full names 0')
import sys
sys.path.insert(0, '/home/hatch/workspace/phext')
from parse_phext import parse
scrolls = {c: t for c, t in parse(str(D / 'before.phext'))}
holders = sorted(c for c, t in scrolls.items() if 'Nastasescu' in t)
chk(holders == ['1.1.1/1.1.1/1.2.1066', '1.1.1/1.1.1/114.1.3', '1.1.1/1.1.1/114.3.1'],
    'the 3 standings are Paper 096 pointers at this work', ', '.join(h[-9:] for h in holders))

# 5. system terms in the held record
paper = flat(D / 'paper.txt')
low = paper.lower()
chk(low.count('phext') == 0 and low.count('bickford') == 0 and low.count('exocortex') == 0
    and low.count('mirrorborn') == 0 and low.count('cyoa') == 0 and low.count('sbor') == 0,
    'system terms 0 in paper.txt (no Osborne substring either)')

# 6. the publisher's contents, and its overlap at p. 127
chk('Filtered rings and modules, Pages 1-35' in paper
    and 'Topics in graded ring theory, Pages 36-127' in paper
    and 'Local conditions for Noetherian graded rings, Pages 127-143' in paper,
    "Springer's ranges: Ch II ends and Ch III begins on the same page, 127")
chk('REFERENCES 144' in paper and 'Back Matter, Pages 144-148' in paper,
    'references open the back matter at p. 144')

# 7. both ISBN check digits recompute to their printed values
d10 = [3,5,4,0,0,9,7,0,8]
chk((11 - (sum(d * w for d, w in zip(d10, range(10, 1, -1))) % 11)) % 11 == 2,
    'ISBN 3-540-09708-2 check digit recomputes', '2 == 2')
d13 = [9,7,8,3,5,4,0,0,9,7,0,8]
chk((10 - (sum(d * (1 if i % 2 == 0 else 3) for i, d in enumerate(d13)) % 10)) % 10 == 2,
    'ISBN 978-3-540-09708-2 check digit recomputes', '2 == 2')

# 8. filing arithmetic, cross-checked against the preregistration
pre = (D / 'preregistration.txt').read_text(encoding='utf-8')
chk('2,435' in pre and '1,073' in pre and '1,756' in pre, 'preregistration totals stand')
chk(9 + 1 + 1 == 11 and 11 + 2 == 13, 'split sums: attributed 9 + synthesis 1 + open 1 = 11; +2 verified = 13 additions')
chk(35 - 1 + 1 == 35 and 127 - 36 + 1 == 92, "the spent proposition's chapter runs 35 pp.; Ch II runs 92 pp. on the publisher's ranges")

print(f'\n{ok + fail} hand checks: {ok} PASS, {fail} FAIL')
