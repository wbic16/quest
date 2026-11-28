import os, re, sys
SRC = os.path.expanduser("~/rh-artifact/x/lean/src")
imp = {}
for root, _, files in os.walk(SRC):
    for f in files:
        if f.endswith(".lean"):
            p = os.path.join(root, f)
            rel = os.path.relpath(p, SRC)[:-5].replace("/", ".")
            with open(p, encoding="utf-8", errors="replace") as fh:
                head = fh.read(20000)
            mods = re.findall(r"^import\s+([\w.]+)", head, re.M)
            imp[rel] = mods
seen = set()
stack = ["Main"]
while stack:
    m = stack.pop()
    if m in seen:
        continue
    seen.add(m)
    for d in imp.get(m, []):
        if d in imp and d not in seen:
            stack.append(d)
print("project modules in Main cone:", len(seen), "of", len(imp))
