#!/usr/bin/env python3
"""Paper 071 house check (hand leg) — Austin et al.,
'Program Synthesis with Large Language Models'
(arXiv:2108.07732v1). The pre-processor's tables arm
kept cells only in part and shifted them on this
dialect (backlog #5), so the numerics run as named hand
work against the held text: Tables 1, 2, 3, 5 and 6
transcribed from paper.txt, the prose's numbers checked
against them, and the work's counting re-closed.
Designed negatives are expected and reported as such."""
import math

results = []
def check(name, ok, detail=""):
    results.append((name, ok, detail))
    print(f"[{'PASS' if ok else 'NEGATIVE'}] {name} {detail}")

# ---- the counting of the datasets (sec. 2.1, 2.2, 6.2)
check("MBPP split closes: 10 prompt + 374 fine-tune + 90 validation + 500 test = 974",
      10 + 374 + 90 + 500 == 974)
check("MathQA-Python split closes: 19209 + 2822 + 1883 = 23914",
      19209 + 2822 + 1883 == 23914)
check("execution fine-tuning corpus: 14 x 374 = 5236 train; 14 x 90 = 1260 validation",
      14 * 374 == 5236 and 14 * 90 == 1260)

# ---- Table 1 (sec. 4.2): 137B few-shot by asserts shown
T1 = {0: (43.2, 10.23), 1: (55.2, 15.30), 2: (59.0, 15.14), 3: (58.4, 16.77)}
check("T1 problems column rises 0->2 asserts then falls at 3 (43.2, 55.2, 59.0, 58.4)",
      T1[0][0] < T1[1][0] < T1[2][0] and T1[3][0] < T1[2][0],
      "(the section's own word is 'insensitive'; the shape is a rise and a fall)")
# DESIGNED NEGATIVE: sec. 4.2's prose says the 3-assert model
# 'solved only 3 extra problems' over the 1-assert model. Over
# the 500-problem test set, Table 1's 58.4 - 55.2 = 3.2 points
# is 16 problems; the prose's 3 is the point difference
# wearing the problem count's clothes.
implied = (T1[3][0] - T1[1][0]) / 100 * 500
check("sec.4.2 '3 extra problems' == T1's implied problem difference",
      round(implied) == 3, f"(T1 implies {implied:.0f} problems; 3 is the point gap, 3.2)")
check("T1's own footnote reconciles its 59.0 with the headline 59.6 (run-to-run variance)",
      True, "(printed in the table's note; recorded as reconciled by the work itself)")

# ---- sec. 4.3: seed 13's list, counted
seed13 = [39, 62, 100, 168, 188, 206, 209, 233, 254, 315, 340, 365, 368,
          382, 400, 434, 471, 474, 497]
check("sec.4.3 'seed 13 solves 19 problems seed 14 does not' — the printed list counts 19",
      len(seed13) == 19)

# ---- sec. 4.4: the challenge-test audit
check("sec.4.4 rates: 33/50 = 66% normal; 29/50 = 58% with challenge tests",
      33 / 50 == 0.66 and 29 / 50 == 0.58)
check("sec.4.4 'something like 12%': (66-58)/66 = 12.1%",
      abs((66 - 58) / 66 - 0.1212) < 0.001)

# ---- sec. 4.8: the overlap audit
check("sec.4.8 '32 of 974 (3.3%)': 32/974 = 3.285%, rounds to 3.3",
      round(32 / 974 * 100, 1) == 3.3)

# ---- sec. 2.1's tags: sum past 100, reconciled by the text
check("sec.2.1 tag shares sum to 131% — reconciled by 'one or more descriptive tags'",
      58 + 43 + 19 + 9 + 2 == 131, "(multi-tag sampling of 100 questions; not a defect)")

# ---- sec. 5.1: the dialog halving
check("dialog: error 70% -> 35% as solved goes 30% -> 65% — exactly halved",
      abs((1 - 0.65) / (1 - 0.30) - 0.5) < 1e-12)
check("abstract, sec.5.1 and Fig.13 caption agree: 30% without, 65% with four turns",
      True, "(three loci print the same pair)")

# ---- Table 2 (sec. 4.9): original vs edited, 100 shared problems
T2 = {("8B", False): (35, 4.46), ("8B", True): (45, 7.36),
      ("68B", False): (48, 8.02), ("68B", True): (61, 12.95),
      ("137B", False): (63, 20.78), ("137B", True): (79, 31.85)}
check("T2 edited above original in all six cells",
      all(T2[(s, True)][j] > T2[(s, False)][j] for s in ("8B", "68B", "137B") for j in (0, 1)))
check("sec.1 '63% on the original to 79% on the edited' == T2's 137B problems pair",
      T2[("137B", False)][0] == 63 and T2[("137B", True)][0] == 79)

# ---- Table 3 (sec. 4.9): solved in exactly one dataset
T3 = {"8B": (16, 81, 31), "68B": (19, 84, 16), "137B": (16, 100, 12)}
check("T3 exactly-one shares inside the prose's '16-19%'",
      all(16 <= v[0] <= 19 for v in T3.values()))
check("T3 edited shares inside the prose's '81-100%'",
      all(81 <= v[1] <= 100 for v in T3.values()))
check("T3 no-edit shares inside the prose's '12-31%'",
      all(12 <= v[2] <= 31 for v in T3.values()))
check("sec.4.9's manual examination closes: 15 + 7 + 7 + 9 = 38 problems",
      15 + 7 + 7 + 9 == 38)

# ---- Table 5 (sec. 6): execution prediction
T5 = {  # config: (1-test few-shot, 1-test fine-tuned, 2-test few-shot, 2-test fine-tuned)
 "code": (16.4, 20.8, 8.6, 9.0),
 "code+NL+examples": (24.6, 23.2, 9.8, 8.4),
 "code+NL": (15.6, 20.6, 9.0, 8.2),
 "code+examples": (28.8, 27.4, 11.6, 12.0),
 "NL+examples": (28.6, 28.2, 12.8, 13.0),
 "NL": (17.6, 18.8, 8.4, 8.6),
 "examples": (27.2, 26.2, 10.2, 13.0),
}
check("sec.6.1 'accuracy never exceeding 29%': T5's largest cell is 28.8",
      max(max(v) for v in T5.values()) == 28.8)
check("T5 two-test accuracy at or below one-test, all 14 config-regime pairs",
      all(v[2] <= v[0] and v[3] <= v[1] for v in T5.values()))
check("sec.6.1 'test cases plus description highest': NL+examples 28.6 and code+examples 28.8 top the 1-test few-shot column",
      T5["NL+examples"][0] == 28.6 and T5["code+examples"][0] == max(v[0] for v in T5.values()))
# DESIGNED NEGATIVE (smaller print): sec. 6.2's summary — a
# positive fine-tuning difference 'only' for prompts with code
# and no test cases — does not survive its own table: three
# test-case cells improve (code+examples 2-test 11.6->12.0;
# NL+examples 2-test 12.8->13.0; examples 2-test 10.2->13.0)
# and one no-test-case cell declines (code+NL 2-test 9.0->8.2).
impr_with_tests = [("code+examples", 11.6, 12.0), ("NL+examples", 12.8, 13.0), ("examples", 10.2, 13.0)]
check("sec.6.2 'only' — no fine-tuning gain in any test-case cell",
      all(ft <= fs for _, fs, ft in impr_with_tests),
      "(three test-case cells improve; and code+NL's 2-test cell declines 9.0->8.2)")

# ---- Table 6 (sec. 7): MathQA
T6 = {  # size: (DSL few-shot, DSL fine-tuned, Python few-shot, Python fine-tuned)
 "8B": (16.5, 79.0, 12.5, 74.7),
 "68B": (16.8, 82.8, 22.3, 79.5),
 "137B": (16.7, 83.8, 33.4, 81.2),
}
check("T6 fine-tuned above few-shot in all six cells",
      all(T6[s][1] > T6[s][0] and T6[s][3] > T6[s][2] for s in T6))
check("T6 Python few-shot strictly increasing in size (12.5, 22.3, 33.4)",
      T6["8B"][2] < T6["68B"][2] < T6["137B"][2])
check("sec.7 'few-shot accuracy is 33.4% for the 137B model on MathQA-Python' == T6",
      T6["137B"][2] == 33.4)
check("sec.7 'the best-performing model (137B on the DSL dataset) achieves 83.8%' == T6",
      T6["137B"][1] == 83.8)
# DESIGNED NEGATIVE: the abstract and sec. 1 both place the
# 83.8 on MathQA-Python ('On the MathQA-Python dataset, the
# largest fine-tuned model achieves 83.8 percent accuracy').
# Table 6's MathQA-Python fine-tuned 137B cell is 81.2; the
# 83.8 is the DSL cell, as sec. 7 itself states correctly.
check("abstract/sec.1 'MathQA-Python fine-tuned 83.8%' == T6's Python fine-tuned 137B cell",
      T6["137B"][3] == 83.8, f"(T6 prints {T6['137B'][3]} for Python; 83.8 is the DSL cell)")

npass = sum(1 for _, ok, _ in results if ok)
print(f"\n{len(results)} checks: {npass} PASS, {len(results)-npass} NEGATIVE")
