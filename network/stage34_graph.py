#!/usr/bin/env python3
"""Part A, stages 3+4: mentions from chapter texts, node merge, queue.
Zero external fetches."""
import json, os, re, sys
sys.path.insert(0, '/home/hatch/workspace/phext')
from parse_phext import parse

HOME = os.path.expanduser('~')
NET = os.path.join(HOME, 'workspace/thirst-quest/network')
TQ = os.path.join(HOME, 'workspace/thirst-quest')
PHEXT = os.path.join(HOME, 'workspace/research-tracker/research.phext')

STOP = set("""January February March April May June July August September October November
December Paper Chapter Section Figure Table Theorem Proposition Corollary Lemma Definition
Example Remark Will Emise MOAT Oracle Fiction True False Unknown Monday Tuesday Wednesday
Thursday Friday Saturday Sunday NetHack Lean Magma Singular ChatGPT Apple Anthropic OpenAI
Google Microsoft Stanford MIT GitHub Wavelet Fringe Study Studies Volume Part Series Book
Library Scroll Coordinate Phext Exocortex Mirrorborn Note Notes Case Step Stage Pass
Cluster Clusters Area Areas Question Questions Concept Concepts Registry Drawing The This
That These Those When While After Before Under Over Between Into From With Without About
Science Nature Annals Journal Proceedings University Press Institute Society Academy""".split())

records = json.load(open(os.path.join(NET, 'chapter_records.json')))
records = {int(k): v for k, v in records.items()}

scrolls = parse(PHEXT)
chaps = {}
for coord, text in scrolls:
    c = int(coord.split('/')[2].split('.')[0])
    if c >= 2:
        chaps.setdefault(c, []).append(text)

SUR = r"[A-ZÀ-Þ][\w\-'’]+"
PAT1 = re.compile(r"(" + SUR + r")(?:\s*&\s*(" + SUR + r")|\s+and\s+(" + SUR + r")|(\s+et\s+al\.))?(?:'s)?\s*\((\d{4})[a-z]?\)")
PAT2 = re.compile(r"\((" + SUR + r")(?:\s*(?:&|and)\s*(" + SUR + r")|(\s+et\s+al\.))?,\s*(\d{4})[a-z]?\)")
ARX = re.compile(r"arXiv:?\s*(\d{4}\.\d{4,5})")

mentions = []  # {chapter, surnames:[...], year, kind}
arxiv_mentions = []  # {chapter, arxiv}
for c in sorted(chaps):
    blob = '\n'.join(chaps[c])
    own_sur = (records[c].get('first_surname') or '').lower()
    own_year = records[c].get('year')
    seen = set()
    for pat in (PAT1, PAT2):
        for m in pat.finditer(blob):
            s1 = m.group(1)
            s2 = m.group(2) if m.lastindex and m.group(2) else None
            yr = int(m.group(m.lastindex))
            if s1 in STOP or (s2 and s2 in STOP):
                continue
            if not (1800 <= yr <= 2027):
                continue
            if s1.lower() == own_sur and yr == own_year:
                continue
            key = (s1.lower(), (s2 or '').lower(), yr)
            if key in seen:
                continue
            seen.add(key)
            mentions.append({'chapter': c, 'surnames': [s1] + ([s2] if s2 else []), 'year': yr})
    seen_a = set()
    for m in ARX.finditer(blob):
        a = m.group(1)
        if a == records[c].get('arxiv') or a in seen_a:
            continue
        seen_a.add(a)
        arxiv_mentions.append({'chapter': c, 'arxiv': a})

# SciNet ch55: also mine the held repo docs (citations the chapter itself rests on)
docs = ['README.md', 'METHODOLOGY.md', 'TASK_DIMENSIONS.md', 'TIME_USE.md', 'WORK_ACTIVITIES.md', 'SURVEYS.md']
seen55 = {(tuple(m['surnames']), m['year']) for m in mentions if m['chapter'] == 55}
for d in docs:
    p = os.path.join(TQ, 'p037', d)
    if not os.path.exists(p):
        continue
    blob = open(p, encoding='utf-8', errors='replace').read()
    for pat in (PAT1, PAT2):
        for m in pat.finditer(blob):
            s1 = m.group(1)
            yr = int(m.group(m.lastindex))
            if s1 in STOP or not (1800 <= yr <= 2027):
                continue
            if (tuple([s1]), yr) in seen55:
                continue
            seen55.add((tuple([s1]), yr))
            mentions.append({'chapter': 55, 'surnames': [s1], 'year': yr, 'via': 'scinet-docs'})
    for m in ARX.finditer(blob):
        arxiv_mentions.append({'chapter': 55, 'arxiv': m.group(1), 'via': 'scinet-docs'})

json.dump({'mentions': mentions, 'arxiv_mentions': arxiv_mentions},
          open(os.path.join(NET, 'mentions.json'), 'w'), indent=0)
print('mentions:', len(mentions), 'arxiv mentions:', len(arxiv_mentions))

# ---------------- stage 4: nodes ---------------------------------------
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

def first_surname_from_authors(authors):
    if not authors:
        return None
    first = re.split(r'\s+and\s+', authors.split(', ')[0])[0].strip()
    toks = first.split()
    return toks[-1].strip('.,') if toks else None

def author_surnames(authors):
    if not authors:
        return []
    out = []
    chunks = re.split(r',\s*|\s+and\s+', authors)
    for ch in chunks:
        ch = ch.strip()
        if not ch or ch == 'et al.':
            continue
        toks = ch.split()
        if toks:
            out.append(toks[-1].strip('.,').lower())
    return out

nodes = {}  # key -> node
def new_node(key):
    return {'key': key, 'title': None, 'authors': None, 'year': None, 'arxiv': None,
            'cited_by': set(), 'sources': set(), 'in_corpus_chapter': None}

bib = [json.loads(l) for l in open(os.path.join(NET, 'bib_edges.jsonl'))]
for e in bib:
    sur = first_surname_from_authors(e['authors'])
    tk = norm_title(e['title'])
    if e['arxiv']:
        key = 'arxiv:' + e['arxiv']
    elif sur and e['year'] and tk:
        key = f"w:{sur.lower()}|{e['year']}|{tk}"
    elif sur and e['year']:
        key = f"w:{sur.lower()}|{e['year']}|?"
    else:
        continue
    n = nodes.setdefault(key, new_node(key))
    if e['title'] and (not n['title'] or len(e['title']) > len(n['title'])):
        n['title'] = e['title']
    if e['authors'] and not n['authors']:
        n['authors'] = e['authors']
    if e['year']:
        n['year'] = e['year']
    if e['arxiv']:
        n['arxiv'] = e['arxiv']
    n['cited_by'].add(e['chapter'])
    n['sources'].add('bibliography')

# index bib nodes for mention merging: (surname, year) -> [keys]
by_sy = {}
for k, n in nodes.items():
    sur = first_surname_from_authors(n['authors'])
    if sur and n['year']:
        by_sy.setdefault((sur.lower(), n['year']), []).append(k)

for m in mentions:
    s1 = m['surnames'][0].lower()
    s2 = m['surnames'][1].lower() if len(m['surnames']) > 1 else None
    yr = m['year']
    cands = by_sy.get((s1, yr), [])
    if s2:
        cands = [k for k in cands if s2 in author_surnames(nodes[k]['authors'])]
    if len(cands) == 1:
        n = nodes[cands[0]]
        n['cited_by'].add(m['chapter'])
        n['sources'].add('mention')
    else:
        key = f"m:{s1}|{s2 or ''}|{yr}"
        n = nodes.setdefault(key, new_node(key))
        if not n['authors']:
            n['authors'] = ' & '.join(m['surnames']) if s2 else m['surnames'][0] + ' et al.'
        n['year'] = yr
        n['cited_by'].add(m['chapter'])
        n['sources'].add('mention')

for am in arxiv_mentions:
    key = 'arxiv:' + am['arxiv']
    n = nodes.setdefault(key, new_node(key))
    n['arxiv'] = am['arxiv']
    if not n['year']:
        n['year'] = 2000 + int(am['arxiv'][:2])
    n['cited_by'].add(am['chapter'])
    n['sources'].add('arxiv-mention')

# tier-3 name mentions: attach on unique surname-set match, else name-node
tier3 = json.load(open(os.path.join(NET, 'tier3.json')))
first_surname_count = {}
pair_map = {}
for k, n in nodes.items():
    surs = author_surnames(n['authors'])
    if surs:
        first_surname_count[surs[0]] = first_surname_count.get(surs[0], 0) + 1
    if len(surs) >= 2:
        pair_map.setdefault(tuple(sorted(surs[:2])), []).append(k)

def name_node(surnames):
    key = 'n:' + '+'.join(surnames)
    n = nodes.setdefault(key, new_node(key))
    if not n['authors']:
        n['authors'] = ' & '.join(s.title() for s in surnames)
    return n

for m in tier3:
    surs = tuple(m['surnames'])
    if len(surs) == 2:
        cands = pair_map.get(surs, [])
        if len(cands) == 1:
            n = nodes[cands[0]]
        else:
            n = name_node(surs)
    else:
        s = surs[0]
        if first_surname_count.get(s, 0) == 1:
            k = next(k for k, n in nodes.items() if author_surnames(n['authors'])[:1] == [s])
            n = nodes[k]
        else:
            n = name_node(surs)
    n['cited_by'].add(m['chapter'])
    n['sources'].add('name-mention')

# in-corpus marking
corpus_arxiv = {v['arxiv']: c for c, v in records.items() if v['arxiv']}
corpus_title = {v['title_key']: c for c, v in records.items() if v['title_key']}
corpus_sy = {}
for c, v in records.items():
    if v['first_surname'] and v['year']:
        corpus_sy.setdefault((v['first_surname'].lower(), v['year']), []).append(c)
for k, n in nodes.items():
    if n['arxiv'] and n['arxiv'] in corpus_arxiv:
        n['in_corpus_chapter'] = corpus_arxiv[n['arxiv']]
        continue
    tk = norm_title(n['title'])
    if tk and tk in corpus_title:
        n['in_corpus_chapter'] = corpus_title[tk]
        continue
    sur = first_surname_from_authors(n['authors'])
    if sur and n['year'] and tk:
        for c in corpus_sy.get((sur.lower(), n['year']), []):
            ck = records[c]['title_key']
            if ck and (ck in tk or tk in ck):
                n['in_corpus_chapter'] = c
                break

out_nodes = []
for k, n in nodes.items():
    out_nodes.append({'key': k, 'title': n['title'], 'authors': n['authors'],
                      'year': n['year'], 'arxiv': n['arxiv'],
                      'cited_by_chapters': sorted(n['cited_by']),
                      'count': len(n['cited_by']),
                      'sources': sorted(n['sources']),
                      'in_corpus_chapter': n['in_corpus_chapter']})
json.dump(out_nodes, open(os.path.join(NET, 'graph.json'), 'w'), indent=1, ensure_ascii=False)

frontier = [n for n in out_nodes if not n['in_corpus_chapter']]
frontier.sort(key=lambda n: (-n['count'], -max(n['cited_by_chapters']), -(n['year'] or 0), n['key']))
with open(os.path.join(NET, 'queue.jsonl'), 'w') as f:
    for i, n in enumerate(frontier, 1):
        f.write(json.dumps({'rank': i, 'key': n['key'], 'title': n['title'],
                            'authors': n['authors'], 'year': n['year'],
                            'arxiv_id': n['arxiv'], 'cited_by_chapters': n['cited_by_chapters'],
                            'status': 'queued'}, ensure_ascii=False) + '\n')
print('nodes total:', len(out_nodes), 'in-corpus nodes:', len(out_nodes) - len(frontier), 'frontier:', len(frontier))
print('top 15:')
for n in frontier[:15]:
    print(' ', n['count'], n['cited_by_chapters'], '|', n['authors'], '|', n['year'], '|', (n['title'] or '(no title)')[:70], '|', n['arxiv'])
