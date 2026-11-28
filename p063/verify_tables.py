#!/usr/bin/env python3
"""Paper 063 hand verification — O'Brien & Lewis,
'Contrastive Decoding Improves Reasoning in Large
Language Models' (arXiv:2309.09117v2).

Every number below was read off the held text layer
(p063/paper.txt, extracted from the held arXiv HTML)
and recomputed here. This script is the named hand
record behind the house check at 81.1.3 and the
caveats at 81.1.4; the harness-shape subset rides in
p063.check. Generation runs are not rerunnable from
this desk and stand attributed at 81.1.1.
"""

FAILS = []

def chk(label, got, want, tol=0.051):
    ok = abs(got - want) <= tol
    print(f"{'PASS' if ok else 'FAIL'}  {label}: got {got}, want {want}")
    if not ok:
        FAILS.append(label)

def disagree(label, recomputed, printed):
    # A recorded disagreement is a finding, not a failure:
    # the recomputation is what the checkfile declares and
    # what 81.1.4 carries.
    print(f"DISAGREE  {label}: recomputed {recomputed}, printed {printed}")

# --- Table 12 (contrastive ranking, LLaMA-65B) ---
b0   = [79.1, 56.1, 84.2, 84.2, 82.6, 52.3, 77.3, 63.5]
b05  = [79.0, 59.5, 84.3, 87.4, 83.1, 53.3, 77.8, 63.4]
b10  = [76.9, 59.7, 84.1, 88.0, 82.9, 53.3, 76.5, 63.2]
chk("T12 beta=0 row sum", sum(b0), 579.3)
chk("T12 beta=0 mean vs printed 72.4", sum(b0) / 8, 72.4)
chk("T12 beta=0.5 row sum", sum(b05), 587.8)
disagree("T12 beta=0.5 mean vs printed Avg", round(sum(b05) / 8, 3), 74.9)
chk("T12 beta=1.0 row sum", sum(b10), 584.6)
disagree("T12 beta=1.0 mean vs printed Avg", round(sum(b10) / 8, 3), 74.5)
chk("T12 HellaSwag at beta=1.0 (text: 88.0)", b10[3], 88.0)

# --- Table 6 (math generation) ---
chk("T6 7B greedy average", (21.0 + 40.2 + 10.7 + 3.0 + 27.3) / 5, 20.4)
chk("T6 65B maj@20 average (MATH excluded)",
    (38.2 + 73.6 + 68.0 + 77.3) / 4, 64.3)
chk("T6 65B GSM8K delta (printed +5.8)", 56.8 - 51.0, 5.8)
chk("T6 30B AQuA delta (printed +6.0)", 29.8 - 23.8, 6.0)
disagree("T6 13B GSM8K delta vs printed", round(22.7 - 17.4, 2), 5.5)
disagree("T6 30B GSM8K delta vs printed", round(43.1 - 35.3, 2), 8.1)

# --- Table 3 vs Table 6: separate greedy runs ---
print("NOTE  T3 greedy GSM8K 13B 17.0 / 30B 35.2 vs T6 17.4 / 35.3"
      " — separate runs, both printed; T30's greedy column"
      " follows T6 (17.4 / 35.3).")
chk("T3 65B beta=1 collapse below greedy", 44.6 < 51.0, True, tol=0)
chk("T3 65B beta=0.25 best (text: beats PaLM-540B 56.5)", 57.7 > 56.5, True, tol=0)

# --- Table 9 (commonsense) ---
chk("T9 65B maj@20 greedy average", (77.0 + 79.3) / 2, 78.2)
chk("T9 65B CD average", (77.1 + 71.5) / 2, 74.3)

# --- Table 15 (error census, 100 GSM8K questions) ---
chk("T15 greedy error sum", 4 + 22 + 24 + 4, 54, tol=0)
chk("T15 CD error sum", 8 + 20 + 21 + 3, 52, tol=0)

# --- Table 18 (sampled generations) ---
chk("T18 sampled-correct gain", 51.1 - 44.6, 6.5)
chk("T18 length near-parity (chars)", 217.2 - 215.2, 2.0)

# --- Table 21 (factual recall) ---
disagree("T21 OBQA delta vs printed", round(57.8 - 60.0, 2), -2.4)
disagree("T21 TriviaQA delta vs printed", round(69.9 - 72.2, 2), -2.1)

# --- Table 24 (synthetic arithmetic expressions) ---
chk("T24 65B harm", 57.6 - 58.4, -0.8)

# --- Section 4.1 FLOP note ---
chk("FLOP ratio 1.5B / 65.2B", 1.5 / 65.2, 0.0230, tol=0.001)
print("NOTE  the printed 3.25% total is the paper's own estimate"
      " (Appendix C), carried attributed; the bare parameter"
      " ratio recomputes to 2.30%.")

# --- Table 27 (FLAN-T5) ---
chk("T27 FLAN-T5 gain at beta=1.0", 17.4 - 16.4, 1.0)

# --- Table 30 (negative prompting, 65B) ---
chk("T30 NP over greedy", 52.0 - 51.0, 1.0)
chk("T30 CD+NP below CD alone", 56.8 - 54.7, 2.1)

# --- Table 33 (checkpoint amateurs, 65B expert) ---
chk("T33 fully-trained 7B amateur harm", 49.9 - 51.0, -1.1)
chk("T33 130B-token checkpoint gain", 57.0 - 51.0, 6.0)

print()
print("FAILURES:", FAILS if FAILS else "none")
print("Recorded disagreements: T12 beta=0.5 Avg, T12 beta=1.0 Avg,")
print("T6 13B GSM8K delta, T6 30B GSM8K delta, T21 OBQA delta,")
print("T21 TriviaQA delta — all carried at 81.1.4.")
