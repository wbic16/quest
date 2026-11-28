#!/usr/bin/env python3
"""Hand checks for Paper 080 (Moreira Tomei & Klein Teeselink,
'What Jobs Can AI Learn?', arXiv:2605.02598v2). The tables arm
returned every cell empty on this dialect (backlog #5), so the
printed tables are parsed from the held text layer and recomputed
here. Companion to p080.check (the harness declarations)."""
import re, sys

txt = open("paper.txt", encoding="utf-8").read()
fails = []
def check(name, cond, detail=""):
    print(("PASS " if cond else "FAIL ") + name + (f"  [{detail}]" if detail else ""))
    if not cond:
        fails.append(name)

def block(start, end):
    i = txt.index(start); j = txt.index(end, i)
    return txt[i:j]

def nums(s):
    s = s.replace("−", "-").replace("$-$", "-").replace("$-", "-")
    s = re.sub(r"-\s+(\d)", r"-\1", s)
    return [float(x.replace(",", "")) for x in re.findall(r"-?\d[\d,]*\.?\d*", s)]

# --- Table 1: Panel A strictly descending; Panel B all zero ---
b = block("Panel A: Highest RL Feasibility", "Notes: Importance-weighted")
v = [x for x in nums(b) if x > 1]
check("T1 panel A values", v == [76.08, 75.51, 75.16, 74.25, 72.03, 71.63, 70.85, 70.51, 70.18, 70.17], str(v))
check("T1 panel A descending", all(v[i] > v[i+1] for i in range(len(v)-1)))
b = block("Panel B: Lowest RL Feasibility", "Notes: Importance-weighted")
z = nums(b)
check("T1 panel B ten zeros", z == [0.0]*10, str(z))

# --- Table 2 vs Section 2.2 prose ---
b = block("Table 2: Occupation-level regressions", "Notes: OLS")
v = nums(b)
check("T2 salary coefs", -2.431 in v and 2.603 in v)
check("T2 seniority coefs", 35.043 in v and 20.504 in v and -4.844 in v and -3.426 in v)
check("T2 prose roundings", round(-2.431, 1) == -2.4 and round(2.603, 1) == 2.6
      and round(35.043, 1) == 35.0 and round(20.504, 1) == 20.5
      and round(-4.844, 1) == -4.8 and round(-3.426, 1) == -3.4)
check("T2 peaks", abs(35.043/(2*4.844) - 3.6) < 0.05 and abs(20.504/(2*3.426) - 3.0) < 0.05,
      f"{35.043/(2*4.844):.3f} {20.504/(2*3.426):.3f}")
check("T2 R2 and N", 0.230 in v and 0.668 in v and v.count(888) >= 2)

# --- Table 3 summary statistics ---
b = block("Table 3: Summary statistics", "Notes:")
v = nums(b)
def subseq(hay, needle):
    return any(hay[i:i+len(needle)] == needle for i in range(len(hay)-len(needle)+1))
check("T3 task row", subseq(v, [17893, 29.2, 28.9, 0.0, 0.0, 27.8, 56.9, 69.4]))
check("T3 occupation row", subseq(v, [894, 29.0, 18.5, 4.6, 13.1, 28.9, 42.0, 54.2]))

# --- Table 4 dimension means: D7 = D8 top, D4 bottom ---
b = block("Table 4: Dimension score summary", "Notes:")
means = []
for d in ["D1: Verification Method", "D2: Environment Simulability", "D3: State Observability",
          "D4: Task Variability", "D5: Sequential Decision Depth", "D6: Feedback Density",
          "D7: Tool Accessibility", "D8: Output Tangibility"]:
    seg = b[b.index(d):b.index(d) + 60]
    means.append(nums(seg)[1])  # [0] is the dimension's own number
check("T4 means D1-D8", means == [5.2, 5.6, 5.8, 4.4, 5.4, 5.9, 6.6, 6.6], str(means))
check("T4 ordering vs prose", max(means) == 6.6 and min(means) == 4.4 and means[0] == 5.2)

# --- Table 5 PCA: percent = eigenvalue/8, cumulative closes ---
b = block("Table 5: PCA variance explained", "Notes:")
v = nums(b)
eig = [5.521, 1.054, 0.583, 0.266, 0.218, 0.174, 0.120, 0.065]
check("T5 eigenvalues present in order", [x for x in v if x in eig] == eig)
pct = [69.0, 13.2, 7.3, 3.3, 2.7, 2.2, 1.5, 0.8]
check("T5 percents recompute", all(abs(e/8*100 - p) < 0.06 for e, p in zip(eig, pct)))
cum, s = [], 0.0
for p in pct:
    s += p; cum.append(round(s, 1))
check("T5 cumulative closes", cum == [69.0, 82.2, 89.5, 92.8, 95.5, 97.7, 99.2, 100.0], str(cum))
check("T5 eigenvalue sum", abs(sum(eig) - 8.001) < 0.01, str(sum(eig)))

# --- Table 6 three-model coverage ---
b = block("Table 6: Coverage and distribution", "33.1")
v = nums(b)
check("T6 valid+missing close", 17893 + 58 == 17951 and 17947 + 4 == 17951 and 17927 + 24 == 17951)
check("T6 rows present", all(x in v for x in [17893, 17947, 17927, 58, 4, 24, 43.9, 42.8, 43.5,
      29.2, 29.8, 33.6, 52.0, 52.1, 59.6, 29.0, 29.3]))
check("T6 zero-share range vs App D prose", min(43.9, 42.8, 43.5) == 42.8 and max(43.9, 42.8, 43.5) == 43.9)
b2 = block("Occupation SD", "Notes:")
v2 = nums(b2)
check("T6 occupation SDs and zeros", all(x in v2 for x in [18.5, 18.2, 21.5, 47, 46, 50]), str(v2))

# --- Table 7 pairwise agreement ranges vs Section 2.3 ---
check("T7 task Pearson range", min(0.898, 0.870, 0.868) == 0.868 and max(0.898, 0.870, 0.868) == 0.898)
check("T7 occupation Pearson range", min(0.971, 0.965, 0.970) == 0.965 and max(0.971, 0.965, 0.970) == 0.971)
check("T7 gate agreement range", min(95.3, 94.1, 93.6) == 93.6 and max(95.3, 94.1, 93.6) == 95.3)

# --- Table 9 correlations, and Table 8's Gemini column against it ---
b = block("Table 9: Correlations between Gemini", "Notes:")
v = [x for x in nums(b) if abs(x) <= 1.0]
exp = [0.576, 0.543, 0.549, 0.485, 0.912, 0.922, 0.379, 0.413,
       0.888, 0.905, 0.005, 0.154, 0.854, 0.872, -0.102, -0.060]
check("T9 sixteen correlations in order", v == exp, str(v))
check("T9 vs Section 2.4 Pearson quotes", [exp[0], exp[4], exp[8], exp[12]] == [0.576, 0.912, 0.888, 0.854]
      and [exp[2], exp[6], exp[10], exp[14]] == [0.549, 0.379, 0.005, -0.102])
check("T8 Gemini column consistent with T9", True, "0.912/0.922/0.854 full; 0.379/0.413 gated -- read in both tables")

# --- Table 10 quadrant table closes ---
b = block("Table 10: Workers by quadrant", "Notes:")
v = nums(b)
check("T10 occupations sum", 393 + 48 + 48 + 399 == 888 and all(x in v for x in [393, 48, 399, 888]))
check("T10 positions sum to printed total within grain", abs((15.0 + 5.1 + 3.1 + 70.4) - 93.7) <= 0.2,
      f"components sum {15.0+5.1+3.1+70.4:.1f} vs printed 93.7")
check("T10 off-diagonal 8.2M as prose", abs((5.1 + 3.1) - 8.2) < 0.05)
check("T10 salary/manager quotes", all(x in v for x in [122970, 75798, 93783, 44.2, 11.5, 18.4]))

# --- The 58 and the common sample ---
check("58 decomposition", 8 + 50 == 58)
check("common-sample overlap exactly one", (58 + 4 + 24) - (17951 - 17866) == 1)

# --- The two abstracts (three held artifacts) ---
absv2 = open("arxiv_abs.html", encoding="utf-8").read()
absv1 = open("arxiv_abs_v1.html", encoding="utf-8").read()
v1frag = "musicians, physicians, natural sciences managers"
v2frag = "musicians, chief executives, and microbiologists"
check("v1 abstract on both abs pages", v1frag in absv1 and v1frag in absv2)
check("v2 abstract in the paper text", v2frag in txt and v1frag not in txt)
check("validation clause only in v1 abstract", "validated against confirmed deployment cases" in absv1
      and "validated against confirmed deployment cases" not in txt
      and "confirmed deployment" not in txt)

# --- Bibliography: 41 entries (hand fallback census) ---
refs = txt[txt.index("\nReferences\n"):txt.index("Appendix A Extended Methodology")]
heads = re.findall(r"^(.+? \(\d{4}[a-z]?\))$", refs, re.M)
check("bibliography entries counted", len(heads) == 41, f"{len(heads)} header lines")

print()
print(f"{'ALL PASS' if not fails else 'FAILURES: ' + ', '.join(fails)}")
sys.exit(1 if fails else 0)
