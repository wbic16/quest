#!/usr/bin/env python3
"""Paper 099 hand checks, beside the harness's.
Every check prints PASS/FAIL with its evidence."""
import hashlib, json, pathlib, re, sys

D = pathlib.Path('/home/hatch/workspace/thirst-quest/p101')
ok = fail = 0
def chk(cond, label, ev=''):
    global ok, fail
    if cond: ok += 1; print(f'PASS {label} {ev}')
    else: fail += 1; print(f'FAIL {label} {ev}')

def sha(p): return hashlib.sha256(pathlib.Path(p).read_bytes()).hexdigest()

# 1. held-record hashes and sizes
chk(sha(D/'paper.pdf') == '0535f114fd7cbaaac6073e504f7852b63909e603364ef948a4453129b18d8373', 'paper.pdf hash')
chk((D/'paper.pdf').stat().st_size == 14994531, 'paper.pdf size')
chk(sha(D/'paper.txt') == 'f19434544edc8a510aa4d61cf17cd254de6ba0079d06198a0f3318edfef0ca04', 'paper.txt hash')
chk((D/'paper.txt').stat().st_size == 273840, 'paper.txt size')
chk(sha(D/'citing036.txt') == 'b919c7d1269880f98ab32d72da368905ce5085e8cfc0717a5a10396e8fffd520', 'citing036 hash')
chk((D/'citing036.txt').stat().st_size == 99893, 'citing036 size')
chk(sha(D/'citing084.txt') == '5fa3f6a67fa5501876b76d324ee5adad92a949bfd03b00f6113e4eb0dde8d2be', 'citing084 identity')
chk(sha(D/'before.phext') == '53300c02623087ef94405c339b8edd5e3a498997b5f1e5956009c54875e2c24e', 'before hash')
item = (D/'numdam-item.html').read_text(encoding='utf-8')
chk('PMIHES_1965__27__55_0' in item and '10.1007/BF02684375' in item, 'numdam item page')

# 2. the queue record and its neighbours
rows = [json.loads(L) for L in pathlib.Path('/home/hatch/workspace/thirst-quest/network/queue.jsonl').read_text(encoding='utf-8').splitlines() if L.strip()]
chk(len(rows) == 624, 'queue rows', str(len(rows)))
r69 = next(r for r in rows if r['rank'] == 69)
chk(r69['key'] == 'w:borel|1965|55 151' and r69['status'] == 'queued' and r69['cited_by_chapters'] == [54]
    and r69['authors'] == 'A. Borel and J. Tits, Groupes réductifs , Publ. Math. Inst. Hautes Études Sci. 27'
    and r69['title'] == ', 55–151' and r69['year'] == 1965, 'rank69 record')
r68 = next(r for r in rows if r['rank'] == 68)
r70 = next(r for r in rows if r['rank'] == 70)
chk(r68['status'] == 'filed' and r68['filed_as'] == 'Paper 098 (Chapter 116)'
    and r70['status'] == 'queued' and r70['key'] == 'arxiv:2606.12288', 'neighbours')

# 3. the citing records
c36 = (D/'citing036.txt').read_text(encoding='utf-8')
chk(c36.count('BT65') == 2, 'citing036 BT65 twice')
chk('The multiplication assertion follows from [ BT65 , Proposition' in c36, 'citing036 spend')
chk('Groupes réductifs , Publ. Math. Inst. Hautes Études Sci. 27 (1965), 55–151.' in c36, 'citing036 bib line')
c84 = (D/'citing084.txt').read_text(encoding='utf-8')
chk('Compléments à l’article' in c84 and 'Publ. Math. Inst. Hautes Études Sci. 41 (1972), 253–276.' in c84, 'citing084 complements entry')

# 4. author standings in the entering book
sys.path.insert(0, '/home/hatch/workspace/phext')
from parse_phext import parse
scrolls = {c: t for c, t in parse(str(D/'before.phext'))}
flat = '\n'.join(scrolls.values())
chk(flat.count('Armand Borel') == 0, 'Armand Borel absent')
chk(flat.count('Jacques Tits') == 0, 'Jacques Tits absent')
chk(flat.count('J. Tits') == 0, 'J. Tits absent')
chk(flat.count('A. Borel') == 4, 'A. Borel four', str(flat.count('A. Borel')))
chk(flat.count('Tits') == 7, 'Tits seven', str(flat.count('Tits')))
chk(flat.count('Borel') == 111, 'Borel 111', str(flat.count('Borel')))
holders = sorted(c.split('/')[-1] for c, t in scrolls.items() if 'Tits' in t)
chk(holders == ['1.5.4', '101.3.1', '111.3.1', '113.3.1', '116.1.3', '116.3.1'], 'Tits holders', str(holders))

# 5. the held text itself
pt = (D/'paper.txt').read_text(encoding='utf-8')
chk(all(pt.count(w) == 0 for w in ('phext', 'phextura', 'exocortex', 'mirrorborn', 'cyoa', 'bickford', 'sbor')), 'system terms absent')
chk('A RMAND B OREL' in pt and 'JACQUES T ITS' in pt, 'cover names')
lines = pt.split('\n')
i311 = next(i for i, L in enumerate(lines) if '3.ii. Proposition' in L)
i312 = next(i for i, L in enumerate(lines) if '3.12' in L)
chk(i311 < i312, 'prop 3.11 position', f'{i311} < {i312}')
chk(pt.count('3.11') == 8, '3.11 flat count', str(pt.count('3.11')))
chk(pt.count('\f') == 98, '98 pages', str(pt.count('\f')))
bi = next(i for i, L in enumerate(lines) if 'BIBLIOGRAPHIE' in L)
ri = next(i for i, L in enumerate(lines) if 'Reçu le' in L)
region = '\n'.join(lines[bi:ri])
chk(len(re.findall(r'\[\d+\]', region)) + region.count('[i]') == 40, 'bibliography forty')

print(f'HAND: {ok} pass, {fail} fail')
sys.exit(1 if fail else 0)
