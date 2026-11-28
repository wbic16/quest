#!/usr/bin/env python3
"""Named hand work (fallback for the panicked moat-prep refs/frontier):
parse the References block of paper.txt into entries, dedupe on
(arXiv ID | surname+year+title-prefix), classify against queue.jsonl."""
import json, re, sys

text = open('paper.txt', encoding='utf-8').read()
lines = text.splitlines()
# find References start and Appendix start
rstart = next(i for i, l in enumerate(lines) if l.strip() == 'References')
astart = next(i for i, l in enumerate(lines) if l.strip() == 'Appendix')
block = lines[rstart:astart]
entries = {}
cur = None
for l in block:
    m = re.match(r'^\[(\d+)\]$', l.strip())
    if m:
        cur = int(m.group(1)); entries[cur] = []
    elif cur is not None and l.strip():
        entries[cur].append(l.strip())
print(f"refseq: {len(entries)} entries, sequence 1..{max(entries)} complete: {sorted(entries) == list(range(1, max(entries)+1))}")

def parse(n, ls):
    joined = ' '.join(ls)
    year = None
    for y in re.findall(r'\b(19|20)\d{2}\b', joined):
        pass
    ym = re.findall(r'\b(?:19|20)\d{2}\b', joined)
    year = ym[-1] if ym else None
    am = re.search(r'arXiv:(\d{4}\.\d{4,5})', joined) or re.search(r'abs/(\d{4}\.\d{4,5})', joined)
    ax = am.group(1) if am else None
    first = ls[0] if ls else ''
    surname = re.split(r'[,\s]', first)[0].lower() if first else ''
    return {'n': n, 'first': first[:80], 'year': year, 'arxiv': ax,
            'surname': surname, 'joined': joined}

refs = [parse(n, entries[n]) for n in sorted(entries)]
json.dump(refs, open('refs_parsed.json', 'w'), indent=1)

queue = [json.loads(l) for l in open('../network/queue.jsonl')]
by_ax = {}
for q in queue:
    if q.get('arxiv_id'): by_ax[q['arxiv_id']] = q
def title_tokens(s):
    return set(re.findall(r'[a-z0-9]+', (s or '').lower()))
for r in refs:
    r['class'] = 'new'; r['match'] = None
    if r['arxiv'] and r['arxiv'] in by_ax:
        q = by_ax[r['arxiv']]
        r['class'] = 'in-queue'; r['match'] = f"rank {q['rank']} ({q['status']})"
        continue
    # surname+title overlap probable tier
    best = None
    for q in queue:
        qa = (q.get('authors') or '').lower()
        if r['surname'] and r['surname'] in qa:
            qt = title_tokens(q.get('title'))
            rt = title_tokens(r['joined'])
            if qt and len(qt & rt) / max(1, len(qt)) >= 0.6:
                best = q; break
    if best:
        r['class'] = 'probable'; r['match'] = f"rank {best['rank']} ({best['status']}) {best.get('title')}"

for r in refs:
    print(f"[{r['n']}] {r['class']:9s} {r['match'] or '':28s} ax={r['arxiv'] or '-':12s} {r['first'][:64]}")
from collections import Counter
print(Counter(r['class'] for r in refs))
