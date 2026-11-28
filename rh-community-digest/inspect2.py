#!/usr/bin/env python3
"""Read-only text inspection of ~/riemann-hypothesis: counts, key files, import cone of Main."""
import os, re, sys
from collections import defaultdict, deque

ROOT = os.path.expanduser("~/riemann-hypothesis")
SRC = os.path.join(ROOT, "src")

# --- per-top-dir file counts and LOC ---
print("=== PER-TOP-DIR .lean counts ===")
total_loc = 0
per = {}
for dirpath, dirnames, filenames in os.walk(SRC):
    for fn in filenames:
        if fn.endswith(".lean"):
            rel = os.path.relpath(os.path.join(dirpath, fn), SRC)
            top = rel.split(os.sep)[0]
            per[top] = per.get(top, 0) + 1
for k in sorted(per, key=lambda k: -per[k]):
    print(f"{k}: {per[k]}")
print(f"TOTAL src .lean: {sum(per.values())}")

print("=== TOTAL LOC (src) ===")
for dirpath, dirnames, filenames in os.walk(SRC):
    for fn in filenames:
        if fn.endswith(".lean"):
            try:
                with open(os.path.join(dirpath, fn), encoding="utf-8", errors="replace") as f:
                    total_loc += sum(1 for _ in f)
            except OSError:
                pass
print(total_loc)

# --- module map: dotted name -> path ---
mod2path = {}
for dirpath, dirnames, filenames in os.walk(SRC):
    for fn in filenames:
        if fn.endswith(".lean"):
            rel = os.path.relpath(os.path.join(dirpath, fn), SRC)[:-5]  # strip .lean
            mod = rel.replace(os.sep, ".")
            mod2path[mod] = os.path.join(dirpath, fn)
# root modules (Statements, Main, Challenge live directly in src/)
print(f"modules mapped: {len(mod2path)}")

imp_re = re.compile(r"^import\s+([A-Za-z0-9_.'₂]+)", re.M)
def imports_of(mod):
    p = mod2path.get(mod)
    if not p:
        return []
    try:
        with open(p, encoding="utf-8", errors="replace") as f:
            text = f.read(200000)
    except OSError:
        return []
    return imp_re.findall(text)

def cone(roots):
    seen = set()
    dq = deque(roots)
    ext = set()
    while dq:
        m = dq.popleft()
        if m in seen:
            continue
        seen.add(m)
        for i in imports_of(m):
            if i in mod2path:
                if i not in seen:
                    dq.append(i)
            else:
                ext.add(i.split(".")[0])
    return seen, ext

for root in (["Main"], ["Statements"], ["Challenge"]):
    c, ext = cone(root)
    print(f"CONE {root}: {len(c)} project modules; external roots touched: {sorted(ext)[:10]}")

# how many project modules import Mathlib (whole) directly
n_mathlib = 0
for m in mod2path:
    if "Mathlib" in imports_of(m):
        n_mathlib += 1
print(f"project modules importing Mathlib* directly: {n_mathlib}")

# union of default targets' cones
default_roots = []
for lib in ["BuildAid","CompanionTheory","Development","Formalism","GroundTheory",
            "GroundTheoryFields","Lemmata","PositivityTheory","ReciprocityTheory","Supplements"]:
    default_roots += [m for m in mod2path if m == lib or m.startswith(lib + ".")]
print(f"default-target root modules: {len(default_roots)}")
c, ext = cone(["Main"] + default_roots)
print(f"CONE Main+all default libs: {len(c)} project modules")

print("DONE2")
