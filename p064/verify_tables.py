#!/usr/bin/env python3
"""Named hand work for Paper 064's house check: the recomputations
the harness's closed declaration set does not reach -- Table 1's
monotonicity audit, the corpus token sums against the printed
total, the mod-23 worked examples (domain computation, the SPEC's
named boundary), and the small-denominator readings of Table 2.
Run over the held text layer and tables.json; prints every result."""
import json, math

t = json.load(open('paper.html.tables.json'))
def rows(i): return t[i]['rows']

print("== Table 3 (idx 7): corpus token sums ==")
corpus = rows(7)
vals = []
for r in corpus[1:]:
    try: vals.append(float(r[-1]))
    except Exception: print("  non-numeric row:", r)
nl = sum(vals[0:4]); code = sum(vals[4:9]); math_ = sum(vals[9:14])
tot = nl + code + math_
print(f"  NL {vals[0:4]} = {nl}")
print(f"  code {vals[4:9]} = {code}")
print(f"  math {vals[9:14]} = {math_}")
print(f"  TOTAL = {tot} M  (printed claim: ~2.3 billion; diff {tot-2300:+.2f} M)")

print("== Table 1 (idx 5): iGSM audit ==")
t1 = rows(5)
data = {}
cur = None
for r in t1[2:]:
    cells = [c for c in r if c != '']
    if cells[0] == 'GPT-2':
        data[('Base','-')] = [float(x) for x in cells[3:]]
    elif cells[0].startswith('×'):
        dep = cells[0].replace('\\times','x').replace('\\','').replace('×','x')
        data[(cur,dep)] = [float(x) if x not in ('–','-') else None for x in cells[1:]]
    else:
        cur = cells[0]
        dep = cells[1].replace('\\times','x').replace('\\','').replace('×','x')
        data[(cur,dep)] = [float(x) if x not in ('–','-') else None for x in cells[2:]]
base = data[('Base','-')]
print("  base (op15,op20,op21,8L-op15):", base)
for k, v in data.items():
    if k[0] == 'Base': continue
    below = [i for i in range(4) if v[i] is not None and v[i] < base[i]]
    print(f"  {k}: {v}  below-base columns: {below}")
cyc = [data[('Cycle', f'xx{i}')] for i in range(1,6)]
print("  cycle op15 series:", [c[0] for c in cyc], "monotone:", all(cyc[i][0] <= cyc[i+1][0] for i in range(4)))
print("  cycle x3 dip at op15:", cyc[2][0], "< x2:", cyc[1][0])
print("  cycle x5 op15 gain over base:", round(cyc[4][0]-base[0],2))

print("== Table 2 (idx 6): real-world deltas ==")
t2 = rows(6)
b = [float(x) for x in t2[3][2:]]; c = [float(x) for x in t2[4][2:]]
names = ['Math500','GPQA','AIME','HumanEval','MBPP']
for n, x, y in zip(names, b, c):
    print(f"  {n}: {x} -> {y}  delta {round(y-x,2)}")
print("  AIME as counts of 30:", b[2]/100*30, "->", c[2]/100*30)
print("  Math500 as counts of 500:", b[0]/100*500, "->", c[0]/100*500)
print("  GPQA-diamond (198) counts:", b[1]/100*198, "->", c[1]/100*198)

print("== Table 7 (idx 11): layer selection ==")
t7 = rows(11)[1]
print("  ", t7, " ordering late>all>none>early:",
      float(t7[4]) > float(t7[2]) > float(t7[1]) > float(t7[3]))

print("== entropy identities (Section 3.1 / 4.1) ==")
h = math.log2(50257)
print(f"  log2(50257) = {h:.4f} (printed 15.6)")
print(f"  640000 x log2(50257) = {640000*h:,.0f} bits (printed ~10M)")
print(f"  2 bits x 5M params = {2*5_000_000:,} bits")

print("== LoRA share (Table 6, idx 10) ==")
print(f"  6078464 / 3218828288 = {6078464/3218828288*100:.4f}% (printed 0.19%)")

print("== worked examples, mod 23 (domain computation) ==")
def chk(label, got, want): print(f"  {label}: {got} == {want} -> {got==want}")
# Section 3.2.1 example: p=10; r=p=10; m=r+p=20; u=11+m mod23
chk("3.2.1 u = (11+20) mod 23", (11+20) % 23, 8)
# E.2 example chain
C=2; X=C; N=C+X; M=(9*N)%23; R=20; A=M+X; s=(A+R)%23; n=s; h=(20*R)%23
x=(n+h)%23; d=(x-h)%23; tt=(21+d)%23; q=x; r=(tt+q)%23; F=r
chk("E.2 M = 9*4 mod 23", M, 13); chk("E.2 s = (15+20) mod 23", s, 12)
chk("E.2 h = 400 mod 23", h, 9);  chk("E.2 x = 12+9", x, 21)
chk("E.2 t = (21+12) mod 23", tt, 10); chk("E.2 r = (10+21) mod 23", r, 8)
chk("E.2 F = r", F, 8)
print("done")
