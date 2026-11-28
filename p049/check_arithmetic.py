#!/usr/bin/env python3
"""Paper 049 house check: recompute the survey's printed counts and
cross-identities from the held v1 text (paper.txt) and HTML (paper.html).
Every check prints PASS/FAIL with the recomputed value."""
import re, sys

t = open('paper.txt', encoding='utf-8').read()
h = open('paper.html', encoding='utf-8').read()
n = re.sub(r'\s+', ' ', t)  # whitespace-normalized text

checks = []
def ck(name, got, want):
    ok = got == want
    checks.append(ok)
    print(f"{'PASS' if ok else 'FAIL'}  {name}: got {got!r}, want {want!r}")

# --- bibliography census ---
ck("bibliography entries (ltx_bibitem)", len(re.findall(r'ltx_bibitem', h)), 98)
ck("Saunshi et al. same work listed (title occurrences)",
   t.count("Reasoning with latent thoughts: On the power of looped transformers"), 3)
ids = re.findall(r'arXiv:(\d{4}\.\d{4,5})', t)
ck("arXiv:2502.12134 (SoftCoT) occurrences", ids.count('2502.12134'), 2)
ck("paper's own id occurrences", ids.count('2505.16782'), 1)
cited = [i for i in ids if i != '2505.16782']
ck("latest cited arXiv id (<= v1 month 2505)", max(cited) <= '2505.99999', True)
print("     latest cited id:", max(cited))

# --- the paper's own typo, in the paper (not the extraction) ---
ck("'llustration' present in paper HTML (Fig.3 caption)", 'llustration' in h, True)

# --- taxonomy arithmetic ---
for name, s in [
    ("perspective 1 token-wise strategies", "Token-wise Strategies"),
    ("perspective 2 internal mechanisms", "Internal Mechanisms"),
    ("perspective 3 analysis and interpretability", "Analysis and Interpretability"),
    ("perspective 4 applications", "Applications"),
]:
    ck(name + " heading present", s in t, True)
ck("discrete tokens section", "Discrete Tokens" in t, True)
ck("continuous tokens section", "Continuous Tokens" in t, True)
ck("intrinsic methods named (single-LLM pipeline)", "Intrinsic" in t and "keep the whole pipeline inside a single LLM" in re.sub(r"\s+"," ",t), True)
ck("auxiliary methods named (separate module)", "Auxiliary" in t and "introduce a separate module" in re.sub(r"\s+"," ",t), True)
ck("structural CoT section", "Structural CoT" in t, True)
ck("representational CoT section", "Representational CoT" in t, True)
ck("analysis wing subsection 1", "Internal Computation Interpretation" in t, True)
ck("analysis wing subsection 2", "Shortcut Mechanisms" in t, True)
ck("analysis wing subsection 3", "Latent Reasoning Dynamics" in t, True)
ck("challenge 1 training difficulties", "Training Difficulties" in t, True)
ck("challenge 2 generalization issues", "Generalization Issues" in t, True)
ck("challenge 3 interpretability concerns", "Interpretability Concerns" in t, True)
for i, s in enumerate(["Alternative Architectures", "Interpretability and Verification",
                       "Training Approaches", "LLM Agents", "Social Intelligence"], 1):
    ck(f"future direction {i} ({s})", s in t, True)
ck("intro challenges numbered (1)(2)(3)",
   all(x in n for x in ["(1) unsupervisable processes", "(2) evaluation gaps", "(3) alignment risks"]), True)
ck("contributions threefold", "threefold" in n, True)

# --- cross-identities against the book's held texts ---
for name, aid in [("Geiping et al. 2025 (Ch 66)", '2502.05171'),
                  ("Hao et al. Coconut", '2412.06769'),
                  ("Shen et al. CODI (Ch 61 imports)", '2502.21074'),
                  ("Cheng & Van Durme CCoT", '2412.13171'),
                  ("Yu et al. RELAY", '2502.08482')]:
    ck(f"cross-identity {name} arXiv:{aid}", aid in ids, True)

# --- the section-1 alignment citation resolves to the duplicated entry ---
ck("S1 cites Xu et al. 2025b for alignment risks",
   "( Xu et al., 2025b ; Ruan et al., 2025 )" in n or "Xu et al., 2025b" in n, True)

# --- byline ---
byline = ["Xinghao Chen", "Anhao Zhao", "Heming Xia", "Xuan Lu", "Hanlin Wang",
          "Yanjun Chen", "Wei Zhang", "Jian Wang", "Wenjie Li", "Xiaoyu Shen"]
ck("all ten authors in held text", all(a in t for a in byline), True)

print()
print("TOTAL:", sum(checks), "/", len(checks), "PASS")
sys.exit(0 if all(checks) else 1)
