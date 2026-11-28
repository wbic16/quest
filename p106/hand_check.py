#!/usr/bin/env python3
"""Paper 101 hand checks — the assertions the checkfile grammar cannot hold.
Run from ~/workspace/thirst-quest/p106."""
import hashlib, json, math, re, sys
sys.path.insert(0, '/home/hatch/workspace/phext')
from parse_phext import parse

fails = []
def chk(name, cond, detail=''):
    print(('PASS' if cond else 'FAIL'), name, detail)
    if not cond: fails.append(name)

# 0. Held-file hashes, measured (the harness grammar carries no hash shape).
for fn, want in (('before.phext', '115d231971b8ab061b0bace726416e24e6388dbad2102c1b1772946cb619a911'),
                 ('paper.txt', 'e4647aefc4bcf8a314b09776900f52b7e8276078384196dbb55107aa15057635'),
                 ('paper.html', 'db4b26ed226ea2e60f706257a316ba30f609a5e1eb3233b815b94bcb9125f2a6'),
                 ('abs.html', '90356414da8e8710265f422bc4455f465cd86651342cfaadc4a788373b253e1b')):
    got = hashlib.sha256(open(fn, 'rb').read()).hexdigest()
    chk(f'sha256 {fn}', got == want)

paper = open('paper.txt', encoding='utf-8').read()
before = dict(parse('before.phext'))
flat_before = '\n'.join(before.values())

# 1. The five theorems and the two propositions stand in the held text.
for t in ('Theorem 1.1.', 'Theorem 1.2.', 'Theorem 1.3.', 'Theorem 1.4.',
          'Theorem 1.5.', 'Theorem 3.1 ([11, Theorem A.4])',
          'Proposition 3.2.', 'Proposition 6.1.'):
    chk(f'held text carries {t}', t in paper)

# 2. Theorem 1.5's bracket constants stand in the held text (TeX dress).
chk('Thm 1.5 bracket (1/4)', r'\frac{1}{4}' in paper)
chk('Thm 1.5 bracket (3/4)', r'\frac{3}{4}' in paper)

# 3. The constants identity: the citing chapter's gamma (kappa = 4 sqrt2 / 3,
# gamma = kappa^{-2/3}) is this paper's constant (1/2)(3/2)^{2/3}.
lhs = 0.5 * (1.5) ** (2.0 / 3.0)
rhs = (4.0 * math.sqrt(2.0) / 3.0) ** (-2.0 / 3.0)
chk('constants identity (1/2)(3/2)^(2/3) == (4sqrt2/3)^(-2/3)',
    abs(lhs - rhs) < 1e-12, f'{lhs:.12f} vs {rhs:.12f}')

# 4. The citing chapter's two spends, on the entering book's bytes:
#    the association priced at 53.1.2, the first-order law at 53.1.4.
chk('53.1.2 spends (Pu) once', before['1.1.1/1.1.1/53.1.2'].count('(Pu)') == 1)
chk('53.1.4 spends (Pu) once', before['1.1.1/1.1.1/53.1.4'].count('(Pu)') == 1)

# 5. Queue neighbours on the bytes: rank 76 the mention record, queued;
#    rank 75 closed non-work (leg 66); rank 77 queued.
rows = [json.loads(L) for L in open('../network/queue.jsonl') if L.strip()]
by_rank = {r['rank']: r for r in rows}
r76 = by_rank[76]
chk('rank 76 is the Pu mention record',
    r76['key'] == 'm:pu||2025' and r76['status'] == 'queued'
    and r76['cited_by_chapters'] == [53] and r76['year'] == 2025)
chk('rank 75 closed non-work', by_rank[75]['status'] == 'non-work')
chk('rank 77 queued', by_rank[77]['status'] == 'queued')

# 6. The bibliography holds 35 numbered entries in the held text.
refs_at = paper.find('\nReferences\n')
ref_lines = [L for L in paper[refs_at:].splitlines() if re.match(r'^\[\d+\]$', L)]
chk('bibliography entries == 35', len(ref_lines) == 35, f'({len(ref_lines)})')

# 7. System terms stand at zero in the held text (the house's own names).
low = paper.lower()
for w in ('phext', 'phextura', 'exocortex', 'mirrorborn', 'cyoa', 'bickford'):
    chk(f'system term {w} == 0', low.count(w) == 0)

# 8. The author's name in the held text: measured, printed for the record.
print('INFO paper.txt count of Fei Pu:', paper.count('Fei Pu'))
print('INFO before.phext count of Fei Pu (flattened):', flat_before.count('Fei Pu'))

# 9. The identification record (leg 67) carries the journal form.
ident = open('../p105/identification.md', encoding='utf-8').read()
chk('leg 67 record carries the Bernoulli form', 'Bernoulli 31' in ident)

print('HAND CHECKS:', 'ALL PASS' if not fails else f'FAILURES {fails}')
sys.exit(1 if fails else 0)
