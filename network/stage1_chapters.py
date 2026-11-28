#!/usr/bin/env python3
"""Part A, stage 1: corpus chapter records. Parses the source index (1.1.3)
in its three historical formats + chapter-scroll fallbacks. Zero fetches."""
import json, os, re, sys
sys.path.insert(0, '/home/hatch/workspace/phext')
from parse_phext import parse

HOME = os.path.expanduser('~')
NET = os.path.join(HOME, 'workspace/thirst-quest/network')
PHEXT = os.path.join(HOME, 'workspace/research-tracker/research.phext')

scrolls = parse(PHEXT)
bycoord = dict(scrolls)
flat = re.sub(r'\s+', ' ', bycoord['1.1.1/1.1.1/1.1.3'])
chaps = {}
for coord, text in scrolls:
    c = int(coord.split('/')[2].split('.')[0])
    chaps.setdefault(c, []).append(text)

def norm_title(t):
    if not t:
        return None
    t = re.sub(r'\$[^$]*\$', ' ', t)
    t = re.sub(r'\\[a-zA-Z]+(\{[^}]*\})?', ' ', t)
    t = t.replace('{', ' ').replace('}', ' ').replace('–', '-').replace('—', '-')
    t = t.lower()
    t = re.sub(r'[^a-z0-9 ]+', ' ', t)
    t = re.sub(r'\s+', ' ', t).strip()
    t = re.sub(r'^(the|a|an)\s+', '', t)
    return t or None

def surname_of(name):
    toks = [t for t in name.strip().strip('.,').split() if t not in ('et', 'al.')]
    return toks[-1].strip('.,') if toks else None

def first_author(authors):
    if not authors:
        return None
    fa = re.split(r',| and | & ', authors)[0]
    return surname_of(fa)

records = {}
# split index into per-label chunks
chunks = re.split(r'(?=(?:Paper \d+|Study S\d+|Fringe F\d+)\s*[—:])', flat)
for chunk in chunks:
    lm = re.match(r'(Paper \d+|Study S\d+|Fringe F\d+)\s*[—:]', chunk)
    if not lm:
        continue
    label = lm.group(1)
    chap = re.search(r'Chapter:\s*1\.1\.1/1\.1\.1/(\d+)\.1\.x', chunk)
    if not chap:
        continue
    c = int(chap.group(1))
    arxiv = re.search(r'arXiv:(\d{4}\.\d{4,5})', chunk)
    arxiv = arxiv.group(1) if arxiv else None
    title = authors = None
    # Format 3 (late): "Paper 036: Junyan Xiao, Jun Yu, <Title> (arXiv..."
    m3 = re.match(re.escape(label) + r':\s*(.+?)\s*\(arXiv', chunk)
    if m3:
        segs = [s.strip() for s in m3.group(1).split(', ')]
        names, titleparts = [], []
        for s in segs:
            words = s.split()
            if not titleparts and words and all(w[0].isupper() or w in ('de', 'van', 'von', 'der') for w in words) and len(words) <= 4:
                names.append(s)
            else:
                titleparts.append(s)
        if names:
            authors = ', '.join(names)
        if titleparts:
            title = ', '.join(titleparts)
    # Format 2 (mid): 'Paper 025 — "Title" (Surnames), arXiv...'
    if not title:
        m2 = re.search(r'[""]([^""]{8,220})[""]\s*\(([^)]{1,60})\),?\s*arXiv', chunk)
        if m2:
            title = m2.group(1).strip()
            authors = m2.group(2).strip()
            # full names follow "submitted ..." sentence: "13 November 2026. Sa'ar Zehavi, of"
            fm = re.search(r'submitted [^.]*\.\s*([A-Z][^,]{2,50}),\s*of', chunk)
            if fm:
                authors = fm.group(1).strip()
    # Format 1 (early): "Paper 001 — arXiv:ID 'Title' — Authors (affil) ..."
    if not title:
        m1 = re.search(r"['‘]([^'’]{8,220})['’]\s*—\s*([^(]+?)(?:\(|\.\s|Taken in)", chunk)
        if m1:
            title = m1.group(1).strip()
            authors = m1.group(2).strip().rstrip(',').strip()
    year = None
    ym = re.search(r'[Ss]ubmitted[^.]*?(\d{4})', chunk)
    if ym:
        year = int(ym.group(1))
    elif arxiv:
        year = 2000 + int(arxiv[:2])
    else:
        ym2 = re.search(r'\((?:arXiv[^)]*?,?\s*)?(\d{4})\)', chunk)
        if ym2:
            year = int(ym2.group(1))
    records[c] = {'chapter': c, 'label': label, 'title': title, 'authors': authors,
                  'arxiv': arxiv, 'year': year, 'first_surname': first_author(authors),
                  'title_key': norm_title(title)}

for c in range(2, 57):
    if c not in records:
        records[c] = {'chapter': c, 'label': None, 'title': None, 'authors': None,
                      'arxiv': None, 'year': None, 'first_surname': None, 'title_key': None}
    r = records[c]
    blob = chaps[c][0]
    if not r['arxiv']:
        a = re.search(r'arXiv:(\d{4}\.\d{4,5})', blob)
        if a:
            r['arxiv'] = a.group(1)
    if r['arxiv'] and not r['year']:
        r['year'] = 2000 + int(r['arxiv'][:2])
    if not r['title']:
        lines = [l.strip().lstrip('#').strip() for l in blob.strip().splitlines() if l.strip()]
        t = lines[0] if lines else ''
        t = re.sub(r'^(Paper \d+|Study S\d+|Fringe F\d+)\s*[—\-:]\s*(DELTA:\s*)?(delta record:\s*)?(source record:\s*)?', '', t)
        t = re.sub(r'\s*\([^)]{2,60}\)\s*$', '', t)
        r['title'] = t
        r['title_key'] = norm_title(t)
    if not r['first_surname']:
        # provenance scroll x.1.6: "Author: Full Name" / "Authors: ..."
        for t in chaps[c]:
            pm = re.search(r'Authors?:\s*([A-Z][A-Za-z.\- ]{2,60}?)(?:\s*\(|,|\n| — )', t)
            if pm and 'check' not in t[:200].lower():
                r['authors'] = pm.group(1).strip()
                r['first_surname'] = first_author(r['authors'])
                break

json.dump(records, open(os.path.join(NET, 'chapter_records.json'), 'w'), indent=1)
print('records:', len(records))
print('no title:', [c for c, v in records.items() if not v['title']])
print('no surname:', [c for c, v in records.items() if not v['first_surname']])
print('no arxiv:', [c for c, v in records.items() if not v['arxiv']])
for c in (2, 20, 42, 50, 55, 56):
    print(records[c])
