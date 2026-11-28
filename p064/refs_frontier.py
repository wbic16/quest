#!/usr/bin/env python3
"""Named hand work (fallback for the moat-prep refs/frontier legs,
which return 0 on this paper's unnumbered author-year bibliography
-- v2 backlog #1): parse the References block of paper.txt into
entries (each begins with a 'Surname et al. (YYYY)' header line),
classify against queue.jsonl by arXiv ID, then surname + title
overlap, probable tier flagged for hand verification."""
import json, re
from collections import Counter

text = open('paper.txt', encoding='utf-8').read().replace('\xa0', ' ')
# p064 adaptation: this paper's text layer uses non-breaking spaces
# inside 'et al.' headers, which defeats the header pattern's literal
# space; normalize before parsing (recorded in the pass distillation).
lines = text.splitlines()
rstart = next(i for i, l in enumerate(lines) if l.strip() == 'References')
astart = next(i for i, l in enumerate(lines) if l.strip().startswith('Appendix A'))
block = lines[rstart + 1:astart]

HDR = re.compile(r"^(.+?)(\s+et al\.)?\s*\((\d{4})([a-z])?\)$")
entries = []
cur = None
for l in block:
    s = l.strip()
    m = HDR.match(s)
    if m and (m.group(2) or ' ' not in m.group(1).strip() or '&' in m.group(1) or ',' in m.group(1)):
        cur = {'head': s, 'year': int(m.group(3)), 'suffix': m.group(4) or '',
               'surname': re.split(r'[\s,&]', m.group(1).strip())[0].lower(),
               'lines': []}
        entries.append(cur)
    elif cur is not None and s:
        cur['lines'].append(s)
print(f"entries: {len(entries)}")

def title_tokens(s):
    return set(re.findall(r'[a-z0-9]+', (s or '').lower()))

queue = [json.loads(l) for l in open('../network/queue.jsonl')]
by_ax = {}
for q in queue:
    if q.get('arxiv_id'):
        by_ax[q['arxiv_id']] = q

for e in entries:
    e['joined'] = ' '.join(e['lines'])
    e['class'] = 'new'; e['match'] = None
    am = re.search(r'arXiv:(\d{4}\.\d{4,5})', e['joined']) or \
        re.search(r'abs/(\d{4}\.\d{4,5})', e['joined'])
    if am and am.group(1) in by_ax:
        q = by_ax[am.group(1)]
        e['class'] = 'in-queue'; e['match'] = f"rank {q['rank']} ({q['status']})"
        continue
    best = None
    for q in queue:
        qa = (q.get('authors') or '').lower()
        if e['surname'] and e['surname'] in qa and \
           abs((q.get('year') or 0) - e['year']) <= 1:
            qt = title_tokens(q.get('title'))
            rt = title_tokens(e['joined'])
            if qt and len(qt & rt) / max(1, len(qt)) >= 0.6:
                best = q; break
    if best:
        e['class'] = 'probable'
        e['match'] = f"rank {best['rank']} ({best['status']}) {best.get('title')}"

for i, e in enumerate(entries, 1):
    print(f"[{i:2d}] {e['class']:9s} {e['match'] or '':52s} {e['head'][:44]:46s} {e['joined'][:60]}")
print(Counter(e['class'] for e in entries))
json.dump(entries, open('refs_parsed.json', 'w'), indent=1)
