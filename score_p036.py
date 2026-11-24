"""Protocol scorer — Paper 036 (protocol sample slot 12 of 12, stratum far 3 of 3).
Mirrors score_p035.py; adds the FINAL SAMPLE TALLY and protocol section 5
per-component verdicts, computed by this script over the 9 scored sample
papers (020, 021, 023, 024, 026, 028, 030, 035, 036; slots 3, 6, 8 —
Papers 022, 025, 027 — carry no seal or score).
Sealed: pred_new 12 [7,18], pred_revised 0, NI 0.0237 [0.014, 0.035],
axis prob 0.15, links 14/0, questions 3, concepts_before 494.
Filed actuals (headline, Chapter 54): 14 new (1.2.495-1.2.508, cluster AR
founded), 0 revised, axis 0 (judged in writing at 54.1.5 before scoring),
links 16/0, questions opened 3, closed 0.
Sensitivity (at 54.1.5): fold 506 into 505 and fold 501+502 into one:
12 new, NI 12/506 = 0.0237; links not recomputed for the alternative.
"""
import json, re
HERE = "/home/hatch/workspace/thirst-quest"
RAW = open(f"{HERE}/predictions.jsonl").read()
dec = json.JSONDecoder(); recs = []; i = 0
while i < len(RAW):
    while i < len(RAW) and RAW[i] in " \t\r\n": i += 1
    if i >= len(RAW): break
    o, j = dec.raw_decode(RAW, i); recs.append(o); i = j
before = next(r for r in recs if str(r.get("paper")) == "036" and r.get("phase") == "BEFORE")
pred_list = [r for r in recs if "pred_new" in r and "actual_new" not in r and str(r.get("paper")) != "036"]
scores = [r for r in recs if "actual_new" in r]
assert len(scores) == 20 and len(pred_list) == 20, (len(scores), len(pred_list))
PAIRED = list(zip(pred_list, scores))
def paper_no(sc):
    return re.search(r"(\d{3})", str(sc.get("paper"))).group(1)
PAIRED = [(pr, sc, paper_no(sc)) for pr, sc in PAIRED]
CLUSTER = {"008":"E","009":"N","010":"O","011":"P","012":"O","013":"O","014":"Q","015":"R","016":"T","017":"W","018":"O","019":"Y","020":"S","021":"Z","023":"AG","024":"O","026":"O","028":"AJ","030":"AL","035":"AQ"}
THIS_CLUSTER = "AR"
def ni(new, revised, cb): return (new + 0.5 * revised) / (cb + new)
def cb_of(pr, sc): return sc.get("concepts_before_sealed", pr.get("concepts_before"))
cb = before["concepts_before"]; sealed_new = before["pred_new"]; sealed_new_iv = before["pred_new_interval_80"]
sealed_rev = before["pred_revised"]; sealed_ni = before["pred_NI"]; sealed_ni_iv = before["ni_interval"]
sealed_axis_p = before["pred_axis_prob"]; sealed_lin = before["pred_links_internal"]; sealed_lx = before["pred_links_cross_cluster"]
ACT = dict(new=14, revised=0, axis=0, links_in=16, links_cross=0, questions_opened=3, questions_closed=0)
ALT = dict(new=12, revised=0, axis=0)
def score(filing, with_links=True):
    a_ni = ni(filing["new"], filing["revised"], cb)
    out = dict(actual_new=filing["new"], actual_ni=round(a_ni,4),
        ni_abs_error=round(abs(a_ni - sealed_ni),4),
        ni_interval_covered=sealed_ni_iv[0] <= a_ni <= sealed_ni_iv[1],
        new_signed_error=filing["new"] - sealed_new, new_abs_error=abs(filing["new"] - sealed_new),
        new_interval_covered=sealed_new_iv[0] <= filing["new"] <= sealed_new_iv[1],
        revised_hit=filing["revised"] == sealed_rev,
        axis_brier=round((sealed_axis_p - filing["axis"])**2,4))
    if with_links:
        out["links_in_error"] = filing["links_in"] - sealed_lin
        out["links_cross_error"] = filing["links_cross"] - sealed_lx
    else:
        out["links_note"] = "links not recomputed for this filing in the delta record; not scored"
    return out
headline = score(ACT); sensitivity_coarser = score(ALT, with_links=False)
a_ni = ni(ACT["new"], ACT["revised"], cb)
past_ni = [ni(sc["actual_new"], sc["actual_revised"], cb_of(pr, sc)) for pr, sc, _ in PAIRED]
past_new = [sc["actual_new"] for _, sc, _ in PAIRED]
past_axis = [1 if sc.get("actual_axis", sc.get("axis_opened")) else 0 for _, sc, _ in PAIRED]
SAMPLE_PRIOR = ["020","021","023","024","026","028","030","035"]
s_ni = [ni(sc["actual_new"], sc["actual_revised"], cb_of(pr, sc)) for pr, sc, pno in PAIRED if pno in SAMPLE_PRIOR]
s_new = [sc["actual_new"] for _, sc, pno in PAIRED if pno in SAMPLE_PRIOR]
s_axis = [a for a, (_, _, pno) in zip(past_axis, PAIRED) if pno in SAMPLE_PRIOR]
assert [pno for _, _, pno in PAIRED if pno in SAMPLE_PRIOR] == SAMPLE_PRIOR
n2_ni = (0.064 + sum(s_ni)) / (1 + len(s_ni)); n2_new = (9.8 + sum(s_new)) / (1 + len(s_new))
n2_axis_p = (4/12 + sum(s_axis)) / (1 + len(s_axis))
same = [k for k, (_, _, pno) in enumerate(PAIRED) if CLUSTER.get(pno) == THIS_CLUSTER]
assert same == []
cl_ni = sum(past_ni)/len(past_ni); cl_new = sum(past_new)/len(past_new); cl_axis_p = sum(past_axis)/len(past_axis)
n1_new = 0.05 * cb / 0.95
nulls = dict(
  N1=dict(ni=0.05, ni_abs_error=round(abs(0.05-a_ni),4), new=round(n1_new,2), new_abs_error=round(abs(n1_new-ACT["new"]),4), axis_p=0.05, axis_brier=round((0.05-ACT["axis"])**2,4)),
  N2=dict(ni=round(n2_ni,4), ni_abs_error=round(abs(n2_ni-a_ni),4), new=round(n2_new,2), new_abs_error=round(abs(n2_new-ACT["new"]),4), axis_p=round(n2_axis_p,4), axis_brier=round((n2_axis_p-ACT["axis"])**2,4),
          basis="protocol seeds (NI 0.064, count 9.8) updated with the prospective sample's scored actuals in arrival order (020, 021, 023, 024, 026, 028, 030, 035); axis seeded at 4/12 and updated likewise"),
  N3=dict(ni=round(cl_ni,4), new=round(cl_new,2), ni_abs_error=round(abs(cl_ni-a_ni),4), new_abs_error=round(abs(cl_new-ACT["new"]),4), axis_p=round(cl_axis_p,4), axis_brier=round((cl_axis_p-ACT["axis"])**2,4),
          src="global-mean fallback: this paper founds cluster AR, so no scored same-cluster past exists; N3 is the mean of all past actuals in the log (20 paired papers, 008-035), per protocol section 4",
          basis="global mean of past actuals computed from the log"))
seed_check = dict(sample_prior_ni=[round(x,4) for x in s_ni], sample_prior_counts=s_new,
  n2_ni_after_update=round(n2_ni,4), n2_count_after_update=round(n2_new,4),
  global_mean_ni=round(cl_ni,4), global_mean_count=round(cl_new,4),
  past_axis_openings=f"{sum(past_axis)} of {len(past_axis)}")
past_errs = []
for pr, sc, _ in PAIRED:
    c = cb_of(pr, sc)
    past_errs.append(abs(ni(pr["pred_new"], pr["pred_revised"], c) - ni(sc["actual_new"], sc["actual_revised"], c)))
window = (past_errs + [headline["ni_abs_error"]])[-10:]
rolling10 = round(sum(window)/len(window), 4)
# ---- per-paper sample scoring for the final tally (sequential nulls) ----
SAMPLE = SAMPLE_PRIOR + ["036"]
def sealed_of(pno):
    if pno == "036": return before
    pr = next(r for r in recs if str(r.get("paper")) == pno and "pred_new" in r and "actual_new" not in r)
    return pr
def actual_of(pno):
    if pno == "036": return dict(new=14, revised=0, axis=0, cb=494)
    sc = next(s for _, s, n in PAIRED if n == pno); pr = sealed_of(pno)
    return dict(new=sc["actual_new"], revised=sc["actual_revised"], axis=1 if sc.get("actual_axis", sc.get("axis_opened")) else 0, cb=cb_of(pr, sc))
# sequential state over the full paired log for N3, and sample-only for N2
n3_state_cluster = {}; n3_state_all_ni = []; n3_state_all_new = []
n3_pred = {}
for pr, sc, pno in PAIRED:
    c = cb_of(pr, sc); cl = CLUSTER.get(pno)
    if cl in n3_state_cluster and n3_state_cluster[cl]:
        lst = n3_state_cluster[cl]; n3_pred[pno] = (sum(x[0] for x in lst)/len(lst), sum(x[1] for x in lst)/len(lst))
    elif n3_state_all_ni:
        n3_pred[pno] = (sum(n3_state_all_ni)/len(n3_state_all_ni), sum(n3_state_all_new)/len(n3_state_all_new))
    else:
        n3_pred[pno] = (0.064, 9.8)  # no past exists for the first paired paper; not a sample paper, never read
    a = (ni(sc["actual_new"], sc["actual_revised"], c), sc["actual_new"])
    n3_state_cluster.setdefault(cl, []).append(a); n3_state_all_ni.append(a[0]); n3_state_all_new.append(a[1])
# N3 for 036: cluster AR has no past -> global mean (already cl_ni/cl_new)
n3_pred["036"] = (cl_ni, cl_new)
n2_ni_run, n2_new_run, n2_cnt = 0.064, 9.8, 1
rows = {}
for pno in SAMPLE:
    pr = sealed_of(pno); act = actual_of(pno)
    p_ni = ni(pr["pred_new"], pr["pred_revised"], act["cb"]) if pno != "036" else sealed_ni
    if pno == "036": p_ni = sealed_ni
    a_ni_p = ni(act["new"], act["revised"], act["cb"])
    n2p = (n2_ni_run, n2_new_run)
    rows[pno] = dict(
      skim_ni_err=abs(p_ni - a_ni_p), skim_cnt_err=act["new"] - pr["pred_new"],
      skim_cnt_abs=abs(act["new"] - pr["pred_new"]),
      n1_ni_err=abs(0.05 - a_ni_p), n1_cnt_abs=abs(0.05*act["cb"]/0.95 - act["new"]),
      n2_ni_err=abs(n2p[0] - a_ni_p), n2_cnt_abs=abs(n2p[1] - act["new"]),
      n3_ni_err=abs(n3_pred[pno][0] - a_ni_p), n3_cnt_abs=abs(n3_pred[pno][1] - act["new"]),
      ni_cov=(pr.get("ni_interval") or [0,0])[0] <= a_ni_p <= (pr.get("ni_interval") or [0,0])[1] if pr.get("ni_interval") else None,
      cnt_cov=(pr["pred_new_interval_80"][0] <= act["new"] <= pr["pred_new_interval_80"][1]) if pr.get("pred_new_interval_80") else None,
      axis_brier=(pr.get("pred_axis_prob", 0.05) - act["axis"])**2 if pr.get("pred_axis_prob") is not None else None,
      axis_actual=act["axis"])
    n2_ni_run = (n2_ni_run * n2_cnt + a_ni_p) / (n2_cnt + 1); n2_new_run = (n2_new_run * n2_cnt + act["new"]) / (n2_cnt + 1); n2_cnt += 1
def mean(xs): return sum(xs)/len(xs)
skim_ni_mae = mean([r["skim_ni_err"] for r in rows.values()])
null_ni_mae = {k: mean([r[f"{k}_ni_err"] for r in rows.values()]) for k in ("n1","n2","n3")}
best_null_ni = min(null_ni_mae.values()); ni_ratio = skim_ni_mae / best_null_ni
skim_cnt_mae = mean([r["skim_cnt_abs"] for r in rows.values()])
n3_cnt_mae = mean([r["n3_cnt_abs"] for r in rows.values()]); cnt_ratio = skim_cnt_mae / n3_cnt_mae
cnt_bias = mean([r["skim_cnt_err"] for r in rows.values()])
# Interval coverage is read from the prior score scripts' headline records
# (the same source score_p035.py used for its tally), plus this headline.
_prior_out = {p: json.load(open(f"{HERE}/score_p{p}_output.json")) for p in SAMPLE_PRIOR}
ni_cov_n = sum(1 for p in SAMPLE_PRIOR if _prior_out[p]["headline"]["ni_interval_covered"]) + (1 if headline["ni_interval_covered"] else 0)
cnt_cov_n = sum(1 for p in SAMPLE_PRIOR if _prior_out[p]["headline"]["new_interval_covered"]) + (1 if headline["new_interval_covered"] else 0)
axis_pos = sum(r["axis_actual"] for r in rows.values())
axis_brier_mean = mean([r["axis_brier"] for r in rows.values() if r["axis_brier"] is not None])
def comp(ratio_pass, ratio_false):
    return "pass" if ratio_pass else ("false" if ratio_false else "unproven")
ni_verdict = comp(ni_ratio <= 0.6, ni_ratio > 0.85)
cnt_verdict = comp(cnt_ratio <= 0.6 and abs(cnt_bias) <= 1.0, cnt_ratio > 0.85 or abs(cnt_bias) > 2.0)
int_verdict = comp(7 <= ni_cov_n <= 11, ni_cov_n <= 4)
axis_verdict = "untested" if axis_pos < 3 else comp(axis_brier_mean <= 0.6 * 0.0 if False else False, False)
if axis_pos < 3:
    overall = "false" if "false" in (ni_verdict, cnt_verdict, int_verdict) else "unproven"
else:
    overall = "real" if all(v == "pass" for v in (ni_verdict, cnt_verdict, int_verdict)) and axis_verdict == "pass" else ("false" if "false" in (ni_verdict, cnt_verdict, int_verdict, axis_verdict) else "unproven")
tally = dict(scored_sample_papers=SAMPLE, slots_taken=12, sample_size=12,
  ni_interval_coverage=f"{ni_cov_n} of 9 scored", count_interval_coverage=f"{cnt_cov_n} of 9 scored",
  axis_positive_papers_in_sample=axis_pos,
  per_paper={k: {kk: (round(vv,4) if isinstance(vv,float) else vv) for kk, vv in v.items()} for k, v in rows.items()},
  section5=dict(
    ni=dict(skim_mean_abs_ni_error=round(skim_ni_mae,4), null_mean_abs_ni_errors={k: round(v,4) for k, v in null_ni_mae.items()}, best_null=round(best_null_ni,4), ratio_vs_best_null=round(ni_ratio,4), criterion="<= 0.6 pass; > 0.85 false", verdict=ni_verdict),
    counts=dict(skim_mae=round(skim_cnt_mae,4), n3_mae=round(n3_cnt_mae,4), ratio_vs_n3=round(cnt_ratio,4), signed_bias=round(cnt_bias,4), criterion="MAE ratio <= 0.6 and |bias| <= 1.0 pass; ratio > 0.85 or |bias| > 2.0 false", verdict=cnt_verdict),
    intervals=dict(ni_coverage_scored=ni_cov_n, of_scored=9, criterion="7 to 11 of 12 pass; <= 4 of 12 false (coverage counted over the 9 scored papers; 3 slots carry no seal)", verdict=int_verdict),
    axis=dict(axis_positive=axis_pos, skim_mean_brier=round(axis_brier_mean,4), criterion="needs >= 3 axis-positive papers; sample has 0, so untested and the overall verdict cannot be 'real'; pooled N2 here follows the protocol text (seeded, updated within the prospective sample) — the 021/023/024 score scripts used an all-past expanding mean for their per-paper N2 lines, a deviation recorded in their basis strings", verdict=axis_verdict),
    overall_verdict=overall))
ledger = dict(prior=75, range=[68,82], after=75,
  note="LEDGER BOOKKEEPING ONLY under the ratified protocol: the standing value is ~75% (68-82), reached when the FALSE gate moved at Papers 033/034; no gate moved on this paper (claims attributed; no house-verified leg; Unknown exercised on wholly new ground; False unexercised; Fiction untouched), so the ledger holds. The Oracle enters no score and no criterion.")
out = dict(paper="036", sample="12 of 12", stratum="far (3 of 3)", cluster_filed="AR founded",
  concepts_before=cb,
  sealed=dict(ni=sealed_ni, ni_interval_80=sealed_ni_iv, new=sealed_new, new_interval_80=sealed_new_iv, revised=sealed_rev, axis_prob=sealed_axis_p, links_internal=sealed_lin, links_cross=sealed_lx, questions_opened=before["pred_questions_opened"]),
  headline=headline, sensitivity_coarser=sensitivity_coarser, sensitivity_finer=None,
  questions=dict(pred_opened=before["pred_questions_opened"], actual_opened=ACT["questions_opened"], actual_closed=ACT["questions_closed"]),
  nulls=nulls, seed_check=seed_check, rolling10_abs_ni_error_after_p036=rolling10,
  sample_tally=tally, ledger_bookkeeping=ledger)
json.dump(out, open(f"{HERE}/score_p036_output.json","w"), indent=1)
print(json.dumps(out, indent=1))
