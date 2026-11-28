#!/usr/bin/env python3
"""Paper 045 house check: recompute the printed arithmetic of
Kang et al., arXiv:2510.04573v1 (LaDiR: Latent Diffusion Enhances
LLMs for Text Reasoning). Values transcribed from the fetched HTML
text (paper.txt), the w/o-Stage-2 row re-verified against the raw
HTML table cells in paper.html."""
fails = []
def chk(name, cond, detail=""):
    print(("PASS " if cond else "FAIL ") + name + ((" :: " + detail) if detail else ""))
    if not cond:
        fails.append(name)

cols = ["MATH", "GSM8K", "Gaokao", "DM-Math", "College", "Olympia", "TheoremQA"]
# Table 1 (pass@1, LLaMA 3.1 8B backbone unless noted)
t1 = {
 "LLaDA Base":      ([36.2, 77.3, 10.2, 29.8, 30.2, 3.0, 16.6], 29.0),
 "LLaDA CoT SFT":   ([39.0, 82.3, 20.1, 43.7, 38.9, 5.9, 20.9], 35.8),
 "Sol-Only SFT":    ([13.3, 16.4, 0.0, 18.2, 15.9, 4.7, 16.9], 12.2),
 "CoT SFT":         ([43.1, 84.5, 30.7, 47.8, 45.7, 10.1, 21.2], 40.4),
 "iCoT":            ([35.2, 61.8, 30.0, 30.6, 37.6, 8.3, 19.5], 31.8),
 "Pause Token":     ([42.1, 83.9, 28.3, 42.4, 31.5, 3.5, 8.3], 34.2),
 "Coconut":         ([37.3, 68.3, 26.8, 33.5, 40.2, 5.8, 11.4], 31.9),
 "Discrete Latent": ([43.2, 83.9, 33.3, 44.7, 47.1, 13.3, 20.3], 40.8),
 "LaDiR":           ([45.2, 84.2, 33.4, 46.3, 48.6, 11.9, 22.9], 41.8),
 "w/o Stage 2":     ([30.7, 57.8, 24.7, 32.0, 32.8, 5.9, 11.9], 32.6),
}
# A printed row average is consistent if it lies within 0.10 of the
# mean of the printed cells (cell rounding +-0.05 plus average
# rounding +-0.05).
for name, (cells, avg) in t1.items():
    m = sum(cells) / 7
    chk(f"T1 avg {name}", abs(m - avg) <= 0.10, f"cells mean {m:.3f} vs printed {avg}")

chk("T1 LaDiR best average", t1["LaDiR"][1] == max(v[1] for v in t1.values()))
latent = ["iCoT", "Pause Token", "Coconut", "Discrete Latent"]
best_latent = max(t1[k][1] for k in latent)
d_pts = t1["LaDiR"][1] - best_latent
d_rel = 100 * d_pts / best_latent
print(f"     LaDiR over best prior latent (Discrete Latent 40.8): +{d_pts:.1f} points, +{d_rel:.2f}% relative")
chk("S4.1 '2%' as points", abs(d_pts - 2.0) <= 0.10, f"points reading gives {d_pts:.1f}")
chk("S4.1 '2%' as relative", abs(d_rel - 2.0) <= 0.5, f"relative reading gives {d_rel:.2f}%")
# Stage 2 claim: LaDiR beats w/o Stage 2 in every cell
chk("S4.1 stage-2 improves all benchmarks (cells)",
    all(a > b for a, b in zip(t1["LaDiR"][0], t1["w/o Stage 2"][0])))

# Table 2 (Countdown): rows = CD-4 P@1, P@100, Div, CD-5 P@1, P@100, Div
t2 = {
 "Dream 7B Base": [16.0, 24.7, 4.1, 4.2, 10.3, 5.6],
 "MGDM":          [91.5, 95.2, 3.2, 46.6, 70.4, 4.9],
 "LLaDA 8B SFT":  [51.2, 75.2, 5.4, 34.4, 45.2, 6.2],
 "LLaMA 8B SFT":  [46.7, 65.3, 3.0, 8.9, 15.4, 3.5],
 "LaDiR":         [76.6, 96.4, 7.3, 38.5, 75.2, 8.9],
}
L = t2["LaDiR"]
chk("S4.2 CD-4 P@1 '>25 points over LLaMA SFT'", L[0] - t2["LLaMA 8B SFT"][0] > 25,
    f"{L[0]-t2['LLaMA 8B SFT'][0]:.1f}")
chk("S4.2 CD-4 P@1 '>20 points over LLaDA SFT'", L[0] - t2["LLaDA 8B SFT"][0] > 20,
    f"{L[0]-t2['LLaDA 8B SFT'][0]:.1f}")
chk("S4.2 CD-4 best P@100", L[1] == max(v[1] for v in t2.values()))
best_div4 = max(v[2] for k, v in t2.items() if k != "LaDiR")
chk("S4.2 CD-4 diversity 'over two points higher than any baseline'",
    L[2] - best_div4 > 2, f"LaDiR {L[2]} vs best baseline {best_div4} = +{L[2]-best_div4:.1f}")
chk("S4.2 CD-5 P@1 'nearly 30 points' over LLaMA SFT",
    29 <= L[3] - t2["LLaMA 8B SFT"][3] < 30, f"{L[3]-t2['LLaMA 8B SFT'][3]:.1f}")
chk("S4.2 CD-5 P@100 'over 30 points' over LLaMA SFT",
    L[4] - t2["LLaMA 8B SFT"][4] > 30, f"{L[4]-t2['LLaMA 8B SFT'][4]:.1f}")
chk("S4.2 CD-5 highest diversity", L[5] == max(v[5] for v in t2.values()))
chk("T2 CD-5 P@1: MGDM (task-specific) above LaDiR, AR claim unaffected",
    t2["MGDM"][3] > L[3] and L[3] > t2["LLaMA 8B SFT"][3] and L[3] > t2["LLaDA 8B SFT"][3])
# Abstract: 'over 30% absolute improvement in both Pass@1 and Pass@100'
for base in ["LLaMA 8B SFT", "Dream 7B Base"]:
    gains = [L[0]-t2[base][0], L[3]-t2[base][3], L[1]-t2[base][1], L[4]-t2[base][4]]
    print(f"     abstract gains vs {base}: P@1 {gains[0]:.1f}/{gains[1]:.1f}, P@100 {gains[2]:.1f}/{gains[3]:.1f}")
chk("Abstract '>30 both' vs LLaMA SFT (same backbone)",
    all(g > 30 for g in [L[0]-t2["LLaMA 8B SFT"][0], L[3]-t2["LLaMA 8B SFT"][3],
                          L[1]-t2["LLaMA 8B SFT"][1], L[4]-t2["LLaMA 8B SFT"][4]]),
    "P@1 gains are +29.9 and +29.6")
chk("Abstract '>30 both' vs Dream 7B Base",
    all(g > 30 for g in [L[0]-t2["Dream 7B Base"][0], L[3]-t2["Dream 7B Base"][3],
                          L[1]-t2["Dream 7B Base"][1], L[4]-t2["Dream 7B Base"][4]]))

# S4.4 adaptive compute prose: 5->10 steps +11.7; 10->30 additional +4.8
# (implied total at 30 = +16.5); 50 steps 'total gain of +9.8'
chk("S4.4 prose totals consistent (9.8 at 50 steps >= 16.5 implied at 30)",
    9.8 >= 11.7 + 4.8, "printed totals: +11.7 at 10, +16.5 implied at 30, +9.8 total at 50")

# Table 4 (Appendix C): latent prediction objectives, CD-4 Pass@1
t4 = {"MSE": 46.0, "x0": 53.0, "eps": 58.0, "v": 62.0, "u (flow matching)": 73.5}
vals = list(t4.values())
chk("T4 objectives monotone, flow matching best",
    vals == sorted(vals) and t4["u (flow matching)"] == max(vals))
print(f"     T4 flow-matching 73.5 vs T2 LaDiR CD-4 P@1 76.6 (ablation config not claimed identical)")

# Table 3 trace: GT and decoded intermediates (Countdown-4)
def ev(s):
    a, op, b, _, r = s.replace(" ", "").partition("=")[0], None, None, None, None
    left, _, res = s.partition("=")
    x, op, y = left.replace(" ", "")[:-0] if False else (None, None, None)
    import re as _re
    m = _re.fullmatch(r"(\d+)([+\-])(\d+)", left.replace(" ", ""))
    v = int(m.group(1)) + int(m.group(3)) if m.group(2) == "+" else int(m.group(1)) - int(m.group(3))
    return v == int(res)
gt = ["43+9=52", "54-25=29", "52+29=81"]
trace = {
 "t=1": None,
 "t=0.8": ["43+8=51", "54-24=30", "51+30=81"],
 "t=0.7": ["43+10=53", "54-25=28", "53+28=81"],
 "t=0.6": ["43+9=52", "54-27=27", "52+27=79"],
 "t=0.5": ["43+9=52", "54-25=29", "52+28=80"],
 "t=0.4": ["43+9=52", "54-25=29", "52+30=82"],
 "t=0.25": gt, "t=0": gt,
}
chk("T3 ground-truth line arithmetically exact", all(ev(s) for s in gt))
bad = [(t, s) for t, rows in trace.items() if rows for s in rows if not ev(s)]
print(f"     trace equations arithmetically wrong: {bad}")
chk("T3 final decode equals ground truth", trace["t=0"] == gt and trace["t=0.25"] == gt)
chk("T3 exactly one wrong equation in the trace (the model's own mid-refinement error)",
    bad == [("t=0.7", "54-25=28")], f"{bad}")

print()
print("FAILS:", len(fails), fails)
