#!/usr/bin/env python3
"""Pass #54 nearest-pair measurement: token-set Jaccard similarity over
canonical concept scrolls 1.2.1-1.2.1145, from the snapshot's bytes.
Reports (a) each BB concept's (1.2.1132-1.2.1145) nearest neighbours in
the whole book, (b) the top pairs within BB, (c) the top cross pairs
between BB and the older book."""
import re, sys
sys.path.insert(0, "/home/hatch/workspace/phext")
from parse_phext import parse

SNAP = "/home/hatch/workspace/thirst-quest/restructure-54/before.phext"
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

BB = list(range(1132, 1146))
print("\n(a) each BB concept's three nearest neighbours in the whole book:")
for n in BB:
    sims = sorted(((jac(n, m), m) for m in concepts if m != n), reverse=True)[:3]
    print(f"  1.2.{n}: " + ", ".join(f"1.2.{m} ({s:.3f})" for s, m in sims))

print("\n(b) top pairs within BB:")
pairs = sorted(((jac(a, b), a, b) for i, a in enumerate(BB) for b in BB[i+1:]), reverse=True)
for s, a, b in pairs[:8]:
    print(f"  1.2.{a} ~ 1.2.{b}: {s:.3f}")

print("\n(c) top cross pairs, BB vs older book (older = 1.2.1-1.2.1131):")
cross = sorted(((jac(a, b), a, b) for a in BB for b in range(1, 1132)), reverse=True)
for s, a, b in cross[:10]:
    print(f"  1.2.{a} ~ 1.2.{b}: {s:.3f}")

print("\n(d) for reference: Pass #53's nearest pair score on this instrument:")
print(f"  1.2.1108 ~ 1.2.615: {jac(1108, 615):.3f}")
print(f"  1.2.884 nearest: " + ", ".join(f"1.2.{m} ({s:.3f})" for s, m in sorted(((jac(884, m), m) for m in concepts if m != 884), reverse=True)[:3]))
