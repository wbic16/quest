import sys
sys.path.insert(0, "/home/hatch/workspace/phext")
from parse_phext import parse

before = dict(parse("before.phext"))
after = dict(parse("after.phext"))
def short(f): return f.split("/")[2]
b = {short(k): v for k, v in before.items()}
a = {short(k): v for k, v in after.items()}
assert set(b) == set(a), "scroll set changed!"
changed = [(k, len(b[k]), len(a[k])) for k in b if b[k] != a[k]]
print("scrolls changed:", changed)
print("added:", [k for k in a if k not in b], "removed:", [k for k in b if k not in a])

rec = a["1.1.5"]; path = a["1.5.5"]; ref = a["1.5.4"]
checks = [
    ("record head once", rec.count("- Pass #53 (2026-11-25; standalone"), 1),
    ("record ahead of #52", rec.index("- Pass #53") < rec.index("- Pass #52"), True),
    ("weighing (i)", rec.count("(i) 1.2.1108, latent prior transport, into"), 1),
    ("weighing (ii)", rec.count("(ii) 1.2.1126, one-sided Kullback-Leibler"), 1),
    ("weighing (iii)", rec.count("(iii) 1.2.1113, the total statistical burden, into"), 1),
    ("weighing (iv)", rec.count("(iv) 1.2.1130, hollow quadratic slices, into"), 1),
    ("weighing (v)", rec.count("(v) 1.2.1125, biased KL-stable sign"), 1),
    ("areas audit marker", rec.count("Areas audit, on the rule 16 audit:"), 1),
    ("next trigger in record", rec.count("Next restructuring pass due at Paper 130 or 1140"), 1),
    ("path entry 30", path.count("30. Paper 100 (Chapter 118)"), 1),
    ("path entry 31", path.count("31. Paper 101 (Chapter 119)"), 1),
    ("path entry 32", path.count("32. Paper 102 (Chapter 120)"), 1),
    ("renumbered entry 33", path.count("33. Breaking the Square-Root"), 1),
    ("old 103 head gone", path.count("103. Breaking the Square-Root"), 0),
    ("summary duplicate gone", path.count("33. Paper 103 (Chapter 121)"), 0),
    ("pass entry head", path.count("Restructuring Pass #53 — run as its"), 1),
    ("old NEXT gone", path.count("STANDS DUE — the 1,120-concept"), 0),
    ("new NEXT operative at end", path.rstrip().endswith("open at Q471."), True),
    ("frontier paragraph", ref.count("Paper 103's frontier (121.3.1)"), 1),
    ("pool at 1,014", ref.count("the would-be pool now stands at 1,014"), 1),
    ("frontier adjacency", ref.count("stands at 995. Paper 103's frontier"), 1),
]
ok = True
for name, got, want in checks:
    status = "PASS" if got == want else "FAIL"
    if got != want: ok = False
    print(f"{status}: {name}: got {got!r} want {want!r}")
print("PARAGRAPH RULE:", "ALL PASS" if ok else "FAILED")
