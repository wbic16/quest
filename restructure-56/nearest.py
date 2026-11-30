#!/usr/bin/env python3
"""Pass #56 nearest-pair measurement: token-set Jaccard similarity over
canonical concept scrolls 1.2.1-1.2.1201, from the snapshot's bytes —
the same instrument as Pass #55's nearest.py. Reports (a) each new
concept's (1.2.1193-1.2.1201) nearest neighbours in the whole book,
(b) the top pairs within the new block, (c) the top cross pairs
between the new block and the older book, (d) the book-wide top
pairs overall, (e) reference scores for earlier passes' pairs."""
import re, sys
sys.path.insert(0, "/home/hatch/workspace/phext")
from parse_phext import parse

SNAP = "/home/hatch/workspace/thirst-quest/restructure-56/before.phext"
scrolls = dict(parse(SNAP))

def short(full):
    return full.split("/")[2]

concepts = {}
for full, text in scrolls.items():
    s = short(full)
    m = re.fullmatch(r"1\.2\.(\d+)", s)
    if m:
        concepts[int(m.group(1))] = text
print("concepts parsed:", len(concepts), "max:", max(concepts))

STOP = set("the a an of to in on for and or is are its it as at by from with into whose which that this these those one two per".split())
def toks(text):
    words = re.findall(r"[a-zà-ÿ][a-zà-ÿ\-']+", text.lower())
    return set(w for w in words if len(w) >= 3 and w not in STOP)

T = {n: toks(t) for n, t in concepts.items()}

def jac(a, b):
    u = T[a] | T[b]
    return len(T[a] & T[b]) / len(u) if u else 0.0

NEW = list(range(1193, 1202))
print("\n(a) each new concept's three nearest neighbours in the whole book:")
for n in NEW:
    sims = sorted(((jac(n, m), m) for m in concepts if m != n), reverse=True)[:3]
    print(f"  1.2.{n}: " + ", ".join(f"1.2.{m} ({s:.3f})" for s, m in sims))

print("\n(b) top pairs within the new block (1193-1201):")
pairs = sorted(((jac(a, b), a, b) for i, a in enumerate(NEW) for b in NEW[i+1:]), reverse=True)
for s, a, b in pairs[:10]:
    print(f"  1.2.{a} ~ 1.2.{b}: {s:.3f}")

print("\n(c) top cross pairs, new block vs older book (1.2.1-1.2.1192):")
cross = sorted(((jac(a, b), a, b) for a in NEW for b in range(1, 1193)), reverse=True)
for s, a, b in cross[:10]:
    print(f"  1.2.{a} ~ 1.2.{b}: {s:.3f}")

print("\n(d) book-wide top pairs overall (all 1,201 concepts):")
allpairs = sorted(((jac(a, b), a, b) for i, a in enumerate(sorted(concepts)) for b in sorted(concepts)[i+1:]), reverse=True)
for s, a, b in allpairs[:12]:
    print(f"  1.2.{a} ~ 1.2.{b}: {s:.3f}")

print("\n(e) reference scores on this instrument:")
print(f"  1.2.1182 ~ 1.2.1188 (Pass #55 nearest): {jac(1182, 1188):.3f}")
print(f"  1.2.1159 ~ 1.2.460 (Pass #55 nearest cross-country): {jac(1159, 460):.3f}")
print(f"  1.2.1132 ~ 1.2.1133 (Pass #54 nearest): {jac(1132, 1133):.3f}")
print("  1.2.884 nearest: " + ", ".join(f"1.2.{m} ({s:.3f})" for s, m in sorted(((jac(884, m), m) for m in concepts if m != 884), reverse=True)[:3]))
print("  1.2.329 nearest: " + ", ".join(f"1.2.{m} ({s:.3f})" for s, m in sorted(((jac(329, m), m) for m in concepts if m != 329), reverse=True)[:3]))
