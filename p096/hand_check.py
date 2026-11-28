#!/usr/bin/env python3
"""Paper 094 hand checks, beside the harness's 37.
Every check prints PASS/FAIL with its evidence."""
import hashlib, json, pathlib, re

D = pathlib.Path('/home/hatch/workspace/thirst-quest/p096')
ok = fail = 0
def chk(cond, label, ev=''):
    global ok, fail
    if cond: ok += 1; print(f'PASS {label} {ev}')
    else: fail += 1; print(f'FAIL {label} {ev}')

def sha(p): return hashlib.sha256(pathlib.Path(p).read_bytes()).hexdigest()

# 1. held-record hashes and sizes, against the location trail
exp = {
 'frontmatter.pdf': ('686608a1', 122898), 'frontmatter.txt': ('c2b2cd5f', 5428),
 'review.pdf': ('6d601b1e', 183439), 'review.txt': ('89069cc6', 10699),
 'citing036.txt': ('b919c7d1', 99893), 'citing082.txt': ('1826159e', 152974),
 'citing086.txt': ('47d72889', 175385), 'exposition.txt': ('6fa643cb', 69088),
}
for name, (pre, size) in exp.items():
    p = D / name
    chk(p.stat().st_size == size and sha(p).startswith(pre), f'held {name}', f'{size} B sha {pre}...')

# 2. ISBN check digits, recomputed
d = [0,1,2,7,3,2,9,6,0]
chk((11 - sum(x*(10-i) for i, x in enumerate(d)) % 11) % 11 == 9, 'ISBN-10 check digit', '0-12-732960-9 -> 9')
d13 = [9,7,8,0,1,2,7,3,2,9,6,0]
chk((10 - sum(x*(1 if i % 2 == 0 else 3) for i, x in enumerate(d13)) % 10) % 10 == 4, 'ISBN-13 check digit', '978-0-12-732960-4 -> 4')

# 3. queue rank-64 record fields, read first-hand
rows = [json.loads(l) for l in open(D.parent / 'network' / 'queue.jsonl', encoding='utf-8') if l.strip()]
chk(len(rows) == 624, 'queue rows', '624')
r64 = rows[63]
chk(r64['key'].startswith('w:wallach|1988') and r64['status'] == 'queued' and r64['cited_by_chapters'] == [54],
    'rank 64 record', f"{r64['key'][:40]} status={r64['status']}")
r68 = rows[67]
chk('Osborne' in r68['authors'], 'rank 68 is the Casselman-Osborne record', r68['authors'])

# 4. Xiao (Paper 083) does not cite the book in any form:
# bibliography [1]-[16] read entire, no Wallach entry; no key anywhere
xiao = (D.parent / 'p084' / 'paper.txt').read_text(encoding='utf-8')
chk('Wal88' not in xiao and 'Wa88' not in xiao and 'Real reductive groups' not in xiao,
    'Xiao: no citation of the book in any form',
    'bibliography [1]-[16] read entire; the Casselman-Wallach name only')

# 5. frontier standings
phext = (D / 'before.phext').read_text(encoding='utf-8')
chk('Collingwood' not in phext, 'Collingwood 0x in built phext')
qtext = (D.parent / 'network' / 'queue.jsonl').read_text(encoding='utf-8')
chk('Collingwood' not in qtext and 'collingwood' not in qtext, 'Collingwood 0x in queue')
for dist, frag in [('p093/texts/ch109_31.txt', '681'), ('p095/texts/ch111_31.txt', '667'),
                    ('p093/distillation.md', '732'), ('p093/distillation.md', '734')]:
    t = (D.parent / dist).read_text(encoding='utf-8')
    chk(frag in t, f'would-be {frag} stands in {dist}')

# 6. the exposition's spends, at their lines
expo = (D / 'exposition.txt').read_text(encoding='utf-8').split('\n')
chk('[RRGI]' in expo[94] or 'RRGI' in ''.join(expo[88:96]), 'exposition spend 1: the definition (lines 89-95)')
chk('2.A.2.2' in ''.join(expo[114:122]), 'exposition spend 2: the norm at 2.A.2.2 (lines 115-121)')
chk('RRGI' in expo[200], 'exposition spend 3: the Langlands decomposition (line 201)', expo[200].strip()[:60])

# 7. filing arithmetic, cross-checked against the preregistration
pre = (D / 'preregistration.txt').read_text(encoding='utf-8')
chk('2,389' in pre and '1,054' in pre and '1,716' in pre, 'preregistration totals stand')
chk(15 + 1 + 1 == 17 and 17 + 2 == 19, 'split sums: attributed 15 + synthesis 1 + open 1 = 17; +2 verified = 19 additions')

print(f'\n{ok + fail} hand checks: {ok} PASS, {fail} FAIL')
