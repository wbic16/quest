#!/usr/bin/env python3
"""Part A, stage 3b: tier-3 name mentions (surname / surname-pair, no year)
from chapter texts and from the source index's per-paper entries.
Zero external fetches."""
import json, os, re, sys
sys.path.insert(0, '/home/hatch/workspace/phext')
from parse_phext import parse

HOME = os.path.expanduser('~')
NET = os.path.join(HOME, 'workspace/thirst-quest/network')
PHEXT = os.path.join(HOME, 'workspace/research-tracker/research.phext')

STOP = set("""January February March April May June July August September October November
December Paper Chapter Section Figure Table Theorem Proposition Corollary Lemma Definition
Example Remark Will Emise MOAT Oracle Fiction True False Unknown Monday Tuesday Wednesday
Thursday Friday Saturday Sunday NetHack Lean Magma Singular ChatGPT Apple Anthropic OpenAI
Google Microsoft Stanford MIT GitHub Wavelet Fringe Study Studies Volume Part Series Book
Library Scroll Coordinate Phext Exocortex Mirrorborn Note Notes Case Step Stage Pass Cluster
Clusters Area Areas Question Questions Concept Concepts Registry Drawing This That These
Those When While After Before Under Over Between Into From With Without About Science Nature
Annals Journal Proceedings University Press Institute Society Academy World Model Models
Proof Result Results Method Methods Problem Problems Theory Function Functions Space Spaces
Group Groups Field Fields Number Numbers Point Points Line Lines Order Type Types Class
Classes Form Forms Part Parts Side End Top Base Level Levels Degree Degrees Power Powers
Term Terms Value Values Mean Means Root Roots Real Complex General Special First Second
Third Full Small Large High Low Long Short Good Bad Free Open Closed Simple Single Double
True False True2026 Alpha Beta Gamma Delta Epsilon Zeta Eta Theta Iota Kappa Lambda Mu Nu
Xi Omicron Pi Rho Sigma Tau Upsilon Phi Chi Psi Omega English French German Latin Greek
American British European Western Eastern Northern Southern Central Royal National
International Standard Modern Classical Contemporary Gaussian Jacobian What Boolean
Hermitian Lagrangian Hamiltonian Euclidean Riemannian Newtonian Bayesian Laplacian Hessian
Abelian Cartesian Markovian Brownian Poissonian Signal""".split())
SINGLE_NAMES = {'harish-chandra'}

SUR = r"[A-ZÀ-Þ][a-zà-þ]+(?:[-][A-ZÀ-Þ][a-zà-þ]+)?"
CTX = r"(?:'s| sequence| functor| modules?| representations?| theorem| lemma| conjecture| process| method| model| inequality| entropy| compactness| regularity| existence| uniqueness| flow| law| distribution| kernel| operator| formula| criterion| principle| approach| algorithm| framework| estimate| estimates| bound| bounds| dimension| equation| equations| transform| hypothesis| problem| construction| argument| proof| school| program| programme| surface| surfaces| manifold| manifolds| geometry| topology| analysis| algebra| physics| dynamics| mechanics| statistics| probability| combinatorics| logic| seminar| school)"
PAIR_HYPH = re.compile(r"\b([A-ZÀ-Þ][a-zà-þ]+)[-–]([A-ZÀ-Þ][a-zà-þ]+)\b")
PAIR_AND = re.compile(r"\b(" + SUR + r")\s+(?:and|&)\s+(" + SUR + r")(?=" + CTX + r"|\s*\()")
SINGLE_POSS = re.compile(r"\b(" + SUR + r")'s\b")
SINGLE_ETAL = re.compile(r"\b(" + SUR + r")\s+et\s+al\.")
SINGLE_THE = re.compile(r"\bthe\s+(" + SUR + r")(?=" + CTX + r")")

records = {int(k): v for k, v in json.load(open(os.path.join(NET, 'chapter_records.json'))).items()}
scrolls = parse(PHEXT)
bycoord = dict(scrolls)
chaps = {}
for coord, text in scrolls:
    c = int(coord.split('/')[2].split('.')[0])
    if c >= 2:
        chaps.setdefault(c, []).append(text)

def author_surnames_of(chapter):
    a = records[chapter].get('authors') or ''
    out = set()
    for ch in re.split(r',\s*|\s+and\s+|\s*&\s*', a):
        toks = ch.strip().split()
        if toks:
            out.add(toks[-1].strip('.,').lower())
    fs = records[chapter].get('first_surname')
    if fs:
        out.add(fs.lower())
    return out

PAIR_STOP = {('computation', 'language'), ('instance', 'specific'), ('cross', 'validation')}

def extract(blob, chapter, sink, via):
    own = author_surnames_of(chapter)
    def ok(s):
        return s not in STOP and len(s) >= 3 and s.lower() not in own
    for m in PAIR_HYPH.finditer(blob):
        s1, s2 = m.group(1), m.group(2)
        pair = (s1 + '-' + s2).lower()
        if pair in SINGLE_NAMES:
            if ok(pair):
                sink.add((chapter, (pair,), via))
            continue
        # hyphenated pair counts only in a citation context (context word,
        # possessive, or a following year) — bare concept pairs are excluded
        tail = blob[m.end():m.end() + 24]
        if not re.match(CTX, tail) and not re.match(r"\s*\(\d{4}", tail) and not tail.startswith("'"):
            continue
        if ok(s1) and ok(s2):
            sink.add((chapter, tuple(sorted((s1.lower(), s2.lower()))), via))
    for m in PAIR_AND.finditer(blob):
        s1, s2 = m.group(1), m.group(2)
        s1 = s1.split('-')[-1]; s2 = s2.split('-')[-1]
        key = tuple(sorted((s1.lower(), s2.lower())))
        if ok(s1) and ok(s2) and key not in PAIR_STOP:
            sink.add((chapter, key, via))
    for pat in (SINGLE_POSS, SINGLE_ETAL, SINGLE_THE):
        for m in pat.finditer(blob):
            s = m.group(1).split('-')[-1]
            if ok(s):
                sink.add((chapter, (s.lower(),), via))

found = set()
for c in sorted(chaps):
    extract('\n'.join(chaps[c]), c, found, 'chapter-text')

# source index per-entry chunks, attributed to their chapters
flat = re.sub(r'\s+', ' ', bycoord['1.1.1/1.1.1/1.1.3'])
chunks = re.split(r'(?=(?:Paper \d+|Study S\d+|Fringe F\d+)\s*[—:])', flat)
lab2chap = {}
for c, v in records.items():
    if v.get('label'):
        lab2chap[v['label']] = c
for chunk in chunks:
    lm = re.match(r'(Paper \d+|Study S\d+|Fringe F\d+)\s*[—:]', chunk)
    if not lm:
        continue
    c = lab2chap.get(lm.group(1))
    if c:
        extract(chunk, c, found, 'source-index')

out = [{'chapter': c, 'surnames': list(s), 'via': v} for c, s, v in sorted(found)]
json.dump(out, open(os.path.join(NET, 'tier3.json'), 'w'), indent=0)
print('tier3 mentions:', len(out))
from collections import Counter
cnt = Counter()
for c, s, v in found:
    cnt[s] += 1
for s, n in cnt.most_common(20):
    print(' ', n, s)
