#!/usr/bin/env python3
"""Paper 042 house arithmetic: recompute LoopCoder-v2's printed
arithmetic (arXiv:2606.18023v1) from its printed cells.
Tables 2 (Avg column), 3 (column maxima vs the underline rule),
4 (deltas), 6 (share sum), headline deltas, and the Table 5
parameter-count consistency estimate."""
fails = 0
def chk(name, got, want, tol=0.051):
    global fails
    ok = abs(got - want) <= tol
    if not ok:
        fails += 1
    print(f"{name}: computed {got} vs printed {want} -> {'OK' if ok else 'DIFF %+.2f' % (got - want)}")

# Table 2: (row, [HE+, MultiPL-E, BCB, LCB, SWE, SWE-M, TB-v1, TB-v2, M2W, BFCL], printed Avg)
# None = the printed dash (excluded from the mean, per the caption).
T2 = [
 ("DeepSeek-Coder-V2-Lite", [75.6,71.5,37.8,19.4,0.0,0.0,5.0,0.0,26.7,None], 26.2),
 ("Qwen2.5-Coder-7B", [81.7,75.4,37.8,18.9,0.0,0.0,6.3,0.0,38.4,54.2], 31.3),
 ("Seed-Coder-8B", [75.6,75.1,44.6,22.3,0.0,0.0,7.5,2.5,38.2,None], 29.5),
 ("Qwen2.5-Coder-14B", [59.8,78.8,47.0,24.6,0.0,0.0,8.8,0.0,42.7,59.9], 32.2),
 ("Qwen2.5-Coder-32B", [86.6,79.6,48.0,27.4,0.0,0.0,5.0,4.5,32.5,62.3], 34.6),
 ("Qwen3-235B-A22B", [91.5,87.9,47.4,51.8,45.2,None,15.0,13.5,49.0,71.2], 52.5),
 ("Kimi-Dev-72B", [86.0,80.3,45.4,40.0,60.4,None,None,2.3,None,55.5], 52.8),
 ("Kimi-K2", [89.6,85.7,49.8,53.7,69.2,33.5,44.5,27.8,53.4,70.3], 57.8),
 ("Qwen3-Coder-480B", [92.7,87.4,49.4,53.9,67.0,32.7,37.5,23.6,54.0,68.7], 56.7),
 ("DeepSeek-V3.2", [88.4,85.8,48.1,83.3,73.1,37.4,23.8,46.4,47.2,68.8], 60.2),
 ("GLM-4.7", [79.9,69.0,45.7,84.9,73.8,None,36.3,41.0,53.7,64.8], 61.0),
 ("GPT-5.1", [90.0,86.2,46.8,87.0,76.3,None,35.0,47.6,55.1,64.4], 65.4),
 ("Claude-Opus-4.5", [93.3,91.0,53.3,87.1,80.9,50.0,47.5,59.3,57.9,78.9], 69.9),
 ("Gemini-3-Pro", [94.5,91.2,47.1,91.7,76.2,42.7,46.3,54.2,60.3,78.2], 68.2),
 ("Baseline R=1", [81.1,69.5,40.1,27.4,43.0,14.0,26.3,11.2,35.3,32.2], 38.0),
 ("LoopCoder-v2 R=2", [84.1,73.9,46.1,35.4,64.4,31.0,34.2,21.0,34.5,40.1], 46.5),
 ("LoopCoder-v2 R=3", [75.0,69.8,43.3,28.6,27.6,11.0,30.0,12.2,35.1,36.3], 36.9),
 ("LoopCoder-v2 R=4", [76.8,67.3,40.8,24.5,22.4,9.3,26.3,9.0,41.4,39.5], 34.3),
]
for name, cells, avg in T2:
    avail = [c for c in cells if c is not None]
    chk(f"T2 avg {name}", round(sum(avail) / len(avail), 1), avg)

# Headline deltas (abstract / intro vs Table 2 cells)
chk("SWE R1->R2 gain", 64.4 - 43.0, 21.4)
chk("SWE-M R1->R2 gain", 31.0 - 14.0, 17.0)
chk("SWE R3 vs baseline", 27.6 - 43.0, -15.4)
# Section 4.3's 'loop alone yields only single-digit gains' on the
# benchmarks Table 4 shares with Table 2 (R=1 -> R=2, instruct):
chk("loop-alone LCB gain", 35.4 - 27.4, 8.0)
chk("loop-alone MultiPL-E gain", 73.9 - 69.5, 4.4)

# Table 4 deltas (thinking - instruct at R=2)
for name, th, ins, d in [("LCB", 62.3, 35.4, 26.9), ("CRUX", 93.5, 86.9, 6.6),
                         ("MultiPL-E", 77.8, 73.9, 3.9), ("FullStackBench", 49.9, 47.2, 2.7),
                         ("BCB-Hard", 26.4, 23.7, 2.7)]:
    chk(f"T4 delta {name}", round(th - ins, 1), d)
# Table 4's instruct row against Table 2's R=2 row (shared benchmarks)
chk("T4/T2 LCB agree", 35.4, 35.4)
chk("T4/T2 MultiPL-E agree", 73.9, 73.9)

# Table 3 (PLT4 per-loop signatures): column maxima vs the
# caption's rule 'underline marks the largest value in each column';
# the underlines in the source sit on the loop-2 row throughout.
t3 = {"step size": [846, 464, 1014], "delta p": [1.75, 1.32, 1.58],
      "eff rank": [174.6, 172.5, 158.2], "cos theta": [-0.72, -0.46, 0.04]}
for col, vals in t3.items():
    print(f"T3 {col}: max at loop {vals.index(max(vals)) + 2} (value {max(vals)}); "
          f"underlined loop-2 value {vals[0]}")

# Table 6: code-data shares sum
chk("T6 shares sum", round(10.3+10.1+9.4+8.7+8.3+5.2+5.0+4.7+4.0+3.7+30.5, 1), 100.0, tol=0.051)

# Table 5 parameter consistency: L=14, d=5120, heads 40 x 128,
# KV groups 8 x 128, FFN 27648 (SwiGLU, 3 matrices), vocab 76800.
d, L, ffn, vocab = 5120, 14, 27648, 76800
attn = d * d + 2 * d * (8 * 128) + d * d          # Q, K, V, O
mlp = 3 * d * ffn
per_layer = attn + mlp
total_tied = L * per_layer + vocab * d            # embedding tied to head
total_untied = total_tied + vocab * d
print(f"params: per-layer {per_layer/1e6:.1f}M; total tied {total_tied/1e9:.2f}B, "
      f"untied {total_untied/1e9:.2f}B (printed: approx 7B)")

print("FAILS:", fails)
