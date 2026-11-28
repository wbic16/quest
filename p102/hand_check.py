#!/usr/bin/env python3
"""Paper 100 hand checks, beside the harness's.
Every check prints PASS/FAIL with its evidence."""
import hashlib, json, pathlib, sys

D = pathlib.Path('/home/hatch/workspace/thirst-quest/p102')
ok = fail = 0
def chk(cond, label, ev=''):
    global ok, fail
    if cond: ok += 1; print(f'PASS {label} {ev}')
    else: fail += 1; print(f'FAIL {label} {ev}')

def sha(p): return hashlib.sha256(pathlib.Path(p).read_bytes()).hexdigest()

# 1. held-record hashes and sizes
chk(sha(D/'paper.html') == '4cc6152881eb7bf1702eaa922548ddb777f3af5f9ac69e751e297c361967f064', 'paper.html hash')
chk(sha(D/'paper.txt') == 'e1f89b1e6dd03a63e2490505da3f84c5786bc56bb4758d7016f979243bdbe12b', 'paper.txt hash')
chk((D/'paper.txt').stat().st_size == 208911, 'paper.txt size')
chk(sha(D/'citing036.txt') == 'b919c7d1269880f98ab32d72da368905ce5085e8cfc0717a5a10396e8fffd520', 'citing036 hash')
chk((D/'citing036.txt').stat().st_size == 99893, 'citing036 size')
chk(sha(D/'before.phext') == 'c935ad040a6b33479393a5c8d86931805b343fb746a712e32e4ba68da77b3df5', 'before hash')
abs_h = (D/'abs.html').read_text(encoding='utf-8')
chk('[Submitted on 10 Jun 2026]' in abs_h and '<strong>[v1]</strong>' in abs_h and '2606.12288v2' not in abs_h, 'abs page: v1 only, submitted 10 Jun 2026')

# 2. the queue record and its neighbours
rows = [json.loads(L) for L in pathlib.Path('/home/hatch/workspace/thirst-quest/network/queue.jsonl').read_text(encoding='utf-8').splitlines() if L.strip()]
chk(len(rows) == 624, 'queue rows', str(len(rows)))
r70 = next(r for r in rows if r['rank'] == 70)
chk(r70['key'] == 'arxiv:2606.12288' and r70['status'] == 'queued' and r70['cited_by_chapters'] == [54]
    and r70['authors'] == 'K. D. Wu, J. Yu' and r70['year'] is None and r70['arxiv_id'] == '2606.12288'
    and r70['title'] == 'Canonical Bernstein-Zelevinsky Filtration and Casselman’s Comparison Conjecture', 'rank70 record')
r69 = next(r for r in rows if r['rank'] == 69)
r71 = next(r for r in rows if r['rank'] == 71)
chk(r69['status'] == 'filed' and r69['filed_as'] == 'Paper 099 (Chapter 117)'
    and r71['status'] == 'queued' and r71['key'] == 'n:casselman', 'neighbours')

# 3. the citing records
c36 = (D/'citing036.txt').read_text(encoding='utf-8')
chk(c36.count('WY26') == 9, 'citing036 WY26 nine')
chk(c36.count('CWYZ26') == 10, 'citing036 CWYZ26 ten')
chk('These three comparisons are also shown in [ WY26 ] .' in c36, 'citing036 comparison spend')
chk('Definition 4.1, Lemma 4.4, Definition 4.16' in c36.replace('\u00a0', ' '), 'citing036 section-2 spend')
chk('Propositions 5.2 and 4.18' in c36.replace('\u00a0', ' '), 'citing036 props spend')
chk('Proposition 4.13 and Theorem 5.3' in c36.replace('\u00a0', ' '), 'citing036 homology spend')
chk('thanks Kei Yuen Chan, Kaidi Wu' in c36.replace('\u00a0', ' '), 'citing036 thanks Kaidi Wu')

# 4. author standings in the entering book
sys.path.insert(0, '/home/hatch/workspace/phext')
from parse_phext import parse
scrolls = {c: t for c, t in parse(str(D/'before.phext'))}
flat = '\n'.join(scrolls.values())
chk(flat.count('Kaidi Wu') == 7, 'Kaidi Wu seven', str(flat.count('Kaidi Wu')))
chk(flat.count('Jun Yu') == 39, 'Jun Yu 39', str(flat.count('Jun Yu')))
chk(flat.count('Hongfeng Zhang') == 5, 'Hongfeng Zhang five')
res = scrolls['1.1.1/1.1.1/1.5.6']
chk('PAPER 082 — Kei Yuen Chan, Kaidi Wu' in ' '.join(res.split()), 'Wu entered at Paper 082')
chk('Jun Yu (already standing' in ' '.join(res.split()), 'Yu standing before Paper 082')

# 5. the held text itself
pt = (D/'paper.txt').read_text(encoding='utf-8')
chk(all(pt.count(w) == 0 for w in ('phext', 'phextura', 'exocortex', 'mirrorborn', 'cyoa', 'bickford')), 'system terms absent')
i = pt.find('sbor')
chk(pt.count('sbor') == 1 and 'Osborne' in pt[i-2:i+8], 'sbor once, inside Osborne', pt[i-10:i+12].replace('\n', ' '))
chk('Date: August 24, 2026' in pt, 'paper date line')
chk('Conjecture 1.1 .' in pt and 'Theorem 1.5 .' in pt and 'Theorem 4.23 .' in pt, 'headline results stand in text')
chk(pt.count('References') >= 1 and '[WZ25]' in pt.replace('\u00a0', ' ') or 'WZ25' in pt, 'bibliography present')

print(f'HAND: {ok} pass, {fail} fail')
sys.exit(1 if fail else 0)
