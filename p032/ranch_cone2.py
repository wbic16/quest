import os, re
SRC = os.path.expanduser("~/rh-artifact/x/lean/src")
imp = {}
owner = {}
for root, _, files in os.walk(SRC):
    for f in files:
        if f.endswith(".lean"):
            p = os.path.join(root, f)
            rel = os.path.relpath(p, SRC)[:-5].replace("/", ".")
            with open(p, encoding="utf-8", errors="replace") as fh:
                txt = fh.read()
            imp[rel] = re.findall(r"^import\s+([\w.]+)", txt[:20000], re.M)
            for name in ("rhOfAll", "allChi", "claimAll", "critAll"):
                if re.search(r"(theorem|def|lemma)\s+" + name + r"\b", txt):
                    owner.setdefault(name, []).append(rel)
print("owners:", owner)
# MainTheoremsAll imports
mt = os.path.join(SRC, "Supplements/Kernels/MainTheoremsAll.lean")
print("MainTheoremsAll content:", open(mt).read()[:600])

def cone(start):
    seen, stack = set(), [start]
    while stack:
        m = stack.pop()
        if m in seen: continue
        seen.add(m)
        for d in imp.get(m, []):
            if d in imp and d not in seen:
                stack.append(d)
    return seen

for name, mods in owner.items():
    for m in mods:
        print(name, "defined in", m, "cone:", len(cone(m)))
print("MainTheoremsAll cone:", len(cone("Supplements.Kernels.MainTheoremsAll")))
print("Main cone:", len(cone("Main")))
