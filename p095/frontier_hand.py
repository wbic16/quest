#!/usr/bin/env python3
"""Hand frontier fallback for Paper 093 (backlog #1: the refs
leg returned 0 on the paper's numbered author-year list).
For each of the paper's 40 references: probe the queue by
surname and the walk's would-be pool (every chapter 3.1
scroll) by a distinctive title phrase. Candidates printed
for hand verification; nothing is classified by this script
alone."""
import json, re, sys, unicodedata
sys.path.insert(0, '/home/hatch/workspace/phext')
sys.path.insert(0, '/home/hatch/workspace/research-tracker/phextura')
from parse_phext import parse
import convert as C

def norm(s):
    return unicodedata.normalize('NFKD', s).encode('ascii', 'ignore').decode().lower()

queue = [json.loads(l) for l in open('/home/hatch/workspace/thirst-quest/network/queue.jsonl')]
d = {C.coord_tuple(c): t for c, t in parse('/home/hatch/workspace/thirst-quest/p095/before.phext')}
frontiers = {c[6]: t for c, t in d.items()
             if len(c) == 9 and c[7] == 3 and c[8] == 1 and c[6] >= 40}

# (ref no, surnames, year, distinctive title phrase)
REFS = [
 (1, ['arthur'], 1983, 'paley-wiener theorem for real reductive'),
 (2, ['ban', 'delorme'], 1988, 'representations spheriques'),
 (3, ['beilinson', 'bernstein'], 1983, 'generalization of casselman'),
 (4, ['borel'], 1972, 'groupes localement compact'),
 (5, ['borel', 'wallach'], 1980, 'continuous cohomology, discrete subgroups'),
 (6, ['bourbaki'], 1955, 'espaces vectoriels topologiques'),
 (7, ['bourbaki'], 1963, 'integration, chapitres 7-8'),
 (8, ['cartier'], 1976, 'vecteurs differentiables'),
 (9, ['casselman'], 1975, 'differential equations satisfied by matrix coefficients'),
 (10, ['casselman'], 1980, 'jacquet modules for real reductive groups'),
 (11, ['casselman'], 1987, 'schwartz space of'),
 (12, ['casselman', 'milicic'], 1982, 'asymptotic behaviour of matrix coefficients of admissible'),
 (13, ['casselman', 'osborne'], 1978, 'restriction of admissible representations to'),
 (14, ['coddington', 'levinson'], 1955, 'theory of ordinary differential equations'),
 (15, ['dixmier', 'malliavin'], 1978, 'factorisations de fonctions'),
 (16, ['ginsburg'], 1978, 'admissible modules on a symmetric space'),
 (17, ['goodman', 'wallach'], 1980, 'whittaker vectors and conical vectors'),
 (18, ['harish-chandra'], 1970, 'harmonic analysis on semi-simple lie groups'),
 (19, ['hecht', 'schmid'], 1983, 'characters, asymptotics'),
 (20, ['helgason'], 1970, 'duality for symmetric spaces'),
 (21, ['hormander'], 1983, 'analysis of linear partial differential operators'),
 (22, ['kashiwara', 'kawai'], 1981, 'holonomic systems of micro'),
 (23, ['kashiwara', 'oshima'], 1978, 'eigenfunctions of invariant differential operators'),
 (24, ['knapp'], 1986, 'representation theory of semi-simple groups'),
 (25, ['kostant'], 1969, 'existence and irreducibility of certain series'),
 (26, ['kostant'], 1978, 'on whittaker vectors and representation theory'),
 (27, ['langlands'], 1973, 'classification of irreducible representations of real algebraic'),
 (28, ['mcconnell'], 1967, 'intersection theorem for a class of non-commutative'),
 (29, ['milicic'], 1977, 'asymptotic behaviour of matrix coefficients of the discrete series'),
 (30, ['mostow'], 1955, 'self-adjoint groups'),
 (31, ['oshima'], 1978, 'realization of riemannian symmetric spaces'),
 (32, ['oshima'], 1980, 'fourier analysis on semi-simple symmetric spaces'),
 (33, ['prischepionok'], 1976, 'natural topologies for linear representations'),
 (34, ['schmid'], 1984, 'boundary value problems for group invariant'),
 (35, ['shahidi'], 1980, 'whittaker models for real groups'),
 (36, ['treves'], 1967, 'topological vector spaces, distributions, and kernels'),
 (37, ['vergne'], 1971, 'integrales d\'entrelacement'),
 (38, ['wallach'], 1983, 'asymptotic expansions of generalized matrix entries'),
 (39, ['warner'], 1972, 'harmonic analysis on semi-simple groups'),
 (40, ['zuckerman'], 1987, 'continuous cohomology and unitary representations'),
]

for no, surnames, year, phrase in REFS:
    print(f'--- ref [{no}] {surnames} {year} :: {phrase}')
    # queue probe by first surname
    for r in queue:
        hay = norm((r.get('authors') or '') + ' ' + (r.get('title') or '') + ' ' + (r.get('key') or ''))
        if surnames[0] in hay:
            print(f'    QUEUE rank {r["rank"]} [{r["status"]}]: {(r.get("authors") or "")[:40]} | {(r.get("title") or "")[:70]} | {r.get("year")}')
    # pool probe by phrase fragment (first 4 words of phrase)
    frag = ' '.join(phrase.split()[:4])
    for ch, t in sorted(frontiers.items()):
        if frag in norm(t):
            print(f'    POOL Ch {ch} 3.1 carries phrase: {frag}')
print('done')
