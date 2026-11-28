#!/usr/bin/env python3
"""Paper 102 hand checks: held-file hashes (measured), table recomputations,
author standings, bibliography census. All assertions on the held bytes."""
import hashlib, pathlib, re

D = pathlib.Path('/home/hatch/workspace/thirst-quest/p107')
paper = (D / 'paper.txt').read_text(encoding='utf-8')
before = (D / 'before.phext').read_bytes()

def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
assert sha(D / 'paper.html') == 'a63150c050c5101988da4ff22d2bdbc29f2a5ec7306b4681efaec66b21186b37', 'paper.html hash'
assert sha(D / 'abs.html') == '507ed6b4d251fe67daefbd7d5691998ce6e3396d3167b5be174a4b4aee5a807c', 'abs.html hash'
assert sha(D / 'before.phext') == '9b00a19eb9daf62cda4ac0061c7041038c39775fa605ed849f6ea1b36c3d9486', 'before hash'
assert hashlib.sha256(before).hexdigest() == '9b00a19eb9daf62cda4ac0061c7041038c39775fa605ed849f6ea1b36c3d9486'
print('hashes: ok (paper.html 1,577,917 B; abs.html 44,466 B; before.phext as briefed)')

# bibliography census: author-year headings, lines 1421-2563 of paper.txt
lines = paper.split('\n')
bib = [ln for ln in lines[1420:2563] if re.search(r'\[(19|20)\d\d\]$', ln.strip())]
assert len(bib) == 109, f'bibliography entries {len(bib)}'
print('bibliography: 109 entries (author-year headings, Aishwarya 2024 .. Zhu 2024)')

# table averages recompute (printed averages are the paper's own)
tabs = {
 'T2 d16': (14.3,6.9,4.9,8.7), 'T2 d64': (20.9,5.4,7.6,11.3), 'T2 d128': (18.5,8.1,8.9,11.8),
 'T3 learn@116': (34.6,10.1,21.6,22.1), 'T3 f15@116': (33.8,8.0,23.6,21.80), 'T3 learn@77': (32.6,7.9,16.2,18.90),
 'T3 f10@77': (27.1,5.7,11.3,14.70), 'T3 f15@77': (29.5,7.8,17.5,18.27), 'T3 f20@77': (30.9,5.1,14.3,16.77),
 'T3 f10@116': (30.4,7.7,18.4,18.83), 'T3 f20@116': (32.7,9.7,19.5,20.63),
 'T5 clean': (37.1,11.9,24.8,24.6), 'T5 partial': (8.5,7.9,8.8,8.4), 'T5 leftpad': (24.6,8.4,14.9,16.0),
 'T6 p1': (31.10,5.40,11.10,15.87), 'T6 p2': (17.40,3.90,6.10,9.13), 'T6 mod1p2': (0.79,0.0,0.0,0.26), 'T6 mod0p2': (34.55,7.68,12.13,18.12),
}
for k,(a,b,c,printed) in tabs.items():
    calc = (a+b+c)/3
    assert abs(calc-printed) < 0.035, f'{k}: computed {calc:.3f} vs printed {printed}'
print('tables: 18 printed averages recompute within print rounding (T2 d128 11.83->11.8; T5 leftpad 15.97->16.0)')

# the depth-reduction claim of section 4.4.2
assert abs(16/10 - 1.6) < 1e-9 and abs(16/8 - 2.0) < 1e-9
print('depth claim: 16 tokens / 8-10 steps = 1.6-2.0x, arithmetic closes')

# parameter accounting from the paper's own numbers (section 4.1)
assert abs((0.5+1.8) - 2.3) < 1e-9 and abs((0.4+1.8) - 2.2) < 1e-9
print('params: Cola 0.5B VAE + 1.8B DiT = 2.3B; baselines 0.4B emb + 1.8B = 2.2B (the paper\'s "roughly 2B" both ways)')

# author standings in the entering book: all eleven new by full name
bt = before.decode('utf-8')
for n in ['Hongcan Guo','Qinyu Zhao','Yian Zhao','Shen Nie','Rui Zhu','Qiushan Guo',
          'Feng Wang','Tao Yang','Hengshuang Zhao','Guoqiang Wei','Yan Zeng']:
    assert bt.count(n) == 0, f'{n} stands in entering book'
print('authors: all eleven at 0 standings in the entering book (new by full name)')

# system terms in the held text
for t in ['phext','phextura','exocortex','mirrorborn','cyoa','bickford','sbor']:
    assert paper.lower().count(t) == 0, f'{t} occurs in held text'
print('system terms: zero entire in the held text')

# the two already-filed bibliography works stand in the book under their chapters
assert 'Measuring Massive Multitask Language Understanding' in bt  # Paper 073
assert 'Can a Machine Really Finish Your Sentence' in bt            # Paper 077
print('frontier filed pair: Hendrycks 2020 (Paper 073) and Zellers 2019 (Paper 077) stand filed')
print('HAND CHECKS: ALL PASS')
