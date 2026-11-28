#!/usr/bin/env python3
"""Part A, stage 2: parse bibliographies of held full texts into edges.
ch42 p025 (label style A), ch43 p026 (alpha labels, HTML), ch44 p027,
ch45 p028, ch51 p033 (bib pages), ch54 p036, ch56 p038. Zero fetches."""
import json, os, re, sys
from html.parser import HTMLParser

HOME = os.path.expanduser('~')
NET = os.path.join(HOME, 'workspace/thirst-quest/network')
TQ = os.path.join(HOME, 'workspace/thirst-quest')

VENUE_HINTS = ('Journal', 'Annals', 'Math.', 'Proc.', 'Trans.', 'Bull.', 'Lecture Notes',
               'Springer', 'Cambridge University', 'preprint', 'arXiv', 'thesis', 'Press',
               'Publ.', 'Int. Math', 'Comm.', 'Adv.', 'Geom.', 'Calc.', 'Invent.', 'Duke',
               'Amer.', 'Acta', 'Arkiv', 'Rendiconti', 'Chelsea', 'Encycl', 'Graduate Texts',
               'vol.', 'Vol.', 'pp.', 'Proceedings', 'Conf.', 'Workshop', 'Reviews',
               'Monograph', 'Contemp.', 'Astérisque', 'Séminaire', 'Heidelberg',
               'New York', 'London', 'Providence', 'Birkhäuser', 'Wiley', 'Zenodo', 'SIAM',
               'NeurIPS', 'ICLR', 'ICML', 'AAAI', 'COLM', 'PMLR', 'OpenReview', 'Atti',
               'Accademia', 'Verlag', 'Benjamin', 'Dover', 'Academic Press', 'AMS', 'EMS',
               'Lincei', 'Univ.', 'Inst.', 'Soc.', 'Reine', 'Differential', 'Anal.', 'Topol.')

def clean_tex(t):
    t = re.sub(r'\$[^$]*\$', ' ', t)
    t = re.sub(r'\\mathbb\{[A-Z]\}', 'R', t)
    t = re.sub(r'\\[a-zA-Z]+', ' ', t)
    return re.sub(r'\s+', ' ', t).strip()

def bib_region(text, start_line=None):
    lines = text.splitlines()
    if start_line:
        return '\n'.join(lines[start_line:])
    idx = None
    for i, l in enumerate(lines):
        if re.match(r'^\s*(References|Bibliography|REFERENCES|BIBLIOGRAPHY)\s*$', l):
            idx = i
    return '\n'.join(lines[idx + 1:]) if idx is not None else ''

def split_bracket(region):
    parts = re.split(r'(?m)^\s*\[([^\]\n]{1,16})\]\s*(?:\n|\s+(?=[A-Z]))', region)
    out = []
    it = iter(parts[1:])
    for key in it:
        try:
            body = next(it)
        except StopIteration:
            break
        out.append((key, None, body))
    return out

LABEL_RE = re.compile(r"^([A-Z][\w\-'’]+(?:\s+et\s+al\.|\s+and\s+[A-Z][\w\-'’]+)?)\s*\((\d{4})[a-z]?\)\s*$")

def split_label(region):
    lines = region.splitlines()
    out, cur = [], None
    for l in lines:
        m = LABEL_RE.match(l.strip())
        if m:
            if cur:
                out.append(cur)
            cur = (m.group(1), int(m.group(2)), [])
        elif cur is not None:
            cur[2].append(l)
    if cur:
        out.append(cur)
    return [(k, y, '\n'.join(b)) for k, y, b in out]

NAME_PAT = re.compile(
    r"(?:[A-ZÀ-Þ]\.\s*){0,3}[A-ZÀ-Þ][\w\-'’]+"
    r"(?:\s+(?:da|de|van|von|der|den|di|la|le)\s+[A-ZÀ-Þ][\w\-'’]+)?"
    r"(?:\s+(?:II|III|IV|Jr\.?))?")

def parse_authors_prefix(e):
    """Consume an initials-style author list from the start of e.
    Returns (authors_str, remainder) or (None, e)."""
    pos, authors = 0, []
    while True:
        m = NAME_PAT.match(e, pos)
        if not m or m.end() == pos:
            break
        name = m.group(0).strip()
        rest = e[m.end():]
        # append the name if it carries an initial, or a separator follows;
        # a bare capitalized word with neither is the title's first word
        if rest and '.' not in name and not re.match(r'\s*(,|and\b|&)', rest):
            break
        authors.append(name)
        if rest.startswith('.'):
            pos = m.end()
            break
        if rest.startswith(', and '):
            pos = m.end() + 6
        elif rest.startswith(', '):
            pos = m.end() + 2
        elif re.match(r'\s+and\s+', rest):
            pos = m.end() + re.match(r'\s+and\s+', rest).end()
        elif rest.startswith(' & '):
            pos = m.end() + 3
        else:
            pos = m.end()
            break
    if not authors:
        return None, e
    return ', '.join(authors), e[pos:]

def title_from_remainder(rem):
    rem = rem.strip()
    rem = re.sub(r'^[.,]\s*', '', rem)
    if not rem:
        return None
    if ' . ' in rem:
        cand = rem.split(' . ')[0].strip()
        if cand and not any(h in cand for h in VENUE_HINTS):
            return cand.rstrip('.')
    if '. ' in rem:
        cand, after = rem.split('. ', 1)
        if any(h in after for h in VENUE_HINTS) or re.search(r'\(\d{4}\)', after) or re.match(r'\d', after):
            if cand and not any(h in cand for h in VENUE_HINTS):
                return cand.rstrip('.')
    segs = [s.strip() for s in rem.split(', ')]
    tparts = []
    for s in segs:
        if re.search(r'\(\d{4}\)', s) or any(h in s for h in VENUE_HINTS) or \
           re.fullmatch(r'[\d.\-– ]+', s or '') or re.fullmatch(r'(I|II|III|IV|V|Part\s+\w+|No\.?\s*\d+)', s or ''):
            break
        tparts.append(s)
    if tparts:
        return ', '.join(tparts).strip().rstrip('.')
    if '. ' in rem:
        return rem.split('. ')[0].strip().rstrip('.')
    return rem.rstrip('.') if len(rem) < 200 else None

def parse_entry(raw, label_year=None):
    e = re.sub(r'\s+', ' ', raw).strip().strip(' ,;')
    if len(e) < 12:
        return None
    arxiv = None
    m = re.search(r'arXiv:?\s*(\d{4}\.\d{4,5})', e) or \
        re.search(r'External Links:\s*(\d{4}\.\d{4,5})', e) or \
        re.search(r'arxiv\.org/abs/(\d{4}\.\d{4,5})', e)
    if m:
        arxiv = m.group(1)
    ym = re.search(r'\((\d{4})\)', e)
    year = int(ym.group(1)) if ym and 1700 <= int(ym.group(1)) <= 2027 else None
    if not year:
        ys = [int(y) for y in re.findall(r'(?<![\d.])(\d{4})(?![\d])', e) if 1700 <= int(y) <= 2027]
        year = ys[-1] if ys else None
    if label_year:
        year = label_year
    authors = title = None
    # style A: authors (YYYY) title (p025) — strict guard
    ma = re.match(r'^(.*?)\s*\((\d{4})\)\s*(.*?)(?:\s*\.\s*External Links|\s+External Links|\s*\.\s*$|\.$)', e)
    if ma:
        g1 = ma.group(1)
        low = [w for w in re.findall(r'\b[a-z]{2,}\b', g1) if w != 'and']
        if len(g1) < 160 and len(low) < 4:
            authors, title = g1.strip(), ma.group(3).strip()
            year = int(ma.group(2))
    if not title and re.match(r'^[A-ZÀ-Þ]\.', e):
        a, rem = parse_authors_prefix(e)
        if a:
            authors = a
            title = title_from_remainder(rem)
    if not title:
        # period style with full names (p038)
        parts = e.split('. ')
        if len(parts) >= 2:
            cand = parts[0].strip()
            if re.fullmatch(r"([A-ZÀ-Þ][\w\-'’]+(\s+[A-ZÀ-Þ][\w\-'’]+)+,\s*)*(and\s+)?[A-ZÀ-Þ][\w\-'’]+(\s+[A-ZÀ-Þ][\w\-'’]+)*", cand):
                authors = cand
                title = parts[1].strip().rstrip('.')
    if title:
        title = clean_tex(title)
    if authors:
        authors = clean_tex(authors)
    if not (title or arxiv):
        return None
    return {'authors': authors, 'title': title, 'year': year, 'arxiv': arxiv, 'raw': e[:400]}

class TextStrip(HTMLParser):
    def __init__(self):
        super().__init__()
        self.out = []
    def handle_data(self, d):
        self.out.append(d)

def html_to_text(path):
    p = TextStrip()
    p.feed(open(path, encoding='utf-8', errors='replace').read())
    return '\n'.join(x for x in (s.strip() for s in p.out) if x)

JOBS = [
    (42, os.path.join(TQ, 'p025/paper.txt'), 'txt', None, 'bracket'),
    (43, os.path.join(TQ, 'p026/paper.html'), 'html', None, 'label'),
    (44, os.path.join(TQ, 'p027/paper.txt'), 'txt', None, 'bracket'),
    (45, os.path.join(TQ, 'p028/paper.txt'), 'txt', None, 'bracket'),
    (51, os.path.join(TQ, 'p033/motp.txt'), 'txt', 54400, 'bracket'),
    (54, os.path.join(TQ, 'p036/paper036.txt'), 'txt', None, 'bracket'),
    (56, os.path.join(TQ, 'p038/paper.txt'), 'txt', None, 'bracket'),
]

edges = []
for chap, path, kind, start, mode in JOBS:
    text = html_to_text(path) if kind == 'html' else open(path, encoding='utf-8', errors='replace').read()
    region = bib_region(text, start)
    entries = split_label(region) if mode == 'label' else split_bracket(region)
    parsed = 0
    for key, lyear, body in entries:
        rec = parse_entry(body, lyear)
        if rec:
            rec['chapter'] = chap
            rec['bibkey'] = key
            edges.append(rec)
            parsed += 1
    print(f'ch{chap}: entries={len(entries)} parsed={parsed}')

with open(os.path.join(NET, 'bib_edges.jsonl'), 'w') as f:
    for e in edges:
        f.write(json.dumps(e, ensure_ascii=False) + '\n')
print('total bib edges:', len(edges))
