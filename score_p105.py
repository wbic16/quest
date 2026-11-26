"""Protocol scorer — Paper 105 (post-sample cron pick; sample closed 12/12
at Paper 036, verdict FALSE; sharpened seal form kept voluntarily).
Sealed (commit 20718c0): pred_new 9 [5,14], pred_revised 1, NI 0.0082
[0.004,0.013], axis prob 0.05, links 12/2, questions 4, concepts_before 1145,
registry_before 2571.
Filed actuals (Chapter 123): 10 new (1.2.1146-1.2.1155, cluster O extended),
0 revised (the seal's target judged a phantom under the revision rule at
123.1.1), axis 0 (judged in writing at 123.1.1 against criteria (a)-(c)
before scoring), links 12/2, questions opened 4, closed 0.
Sensitivity: the exact-calibrated threshold (1.2.1155) folded into the
certificate (1.2.1147) — the permitted coarser filing: 9 new, NI 9/1154.
Nulls follow score_p036.py's construction over the paired log (Papers
008-036 era pairs): N1 flat; N2 protocol seeds updated with the prospective
sample's scored actuals; N3 same-cluster (O) past mean over the paired log.
"""
import json, re
HERE = "/home/hatch/workspace/thirst-quest"
RAW = open(f"{HERE}/predictions.jsonl").read()
dec = json.JSONDecoder(); recs = []; i = 0
while i < len(RAW):
    while i < len(RAW) and RAW[i] in " \t\r\n": i += 1
    if i >= len(RAW): break
    o, j = dec.raw_decode(RAW, i); recs.append(o); i = j
before = next(r for r in recs if str(r.get("paper")) == "105" and r.get("phase") == "BEFORE")
pred_list = [r for r in recs if "pred_new" in r and "actual_new" not in r and str(r.get("paper")) != "105"]
scores = [r for r in recs if "actual_new" in r]
PAIRED = list(zip(pred_list[:20], scores[:20]))
def paper_no(sc): return re.search(r"(\d{3})", str(sc.get("paper"))).group(1)
PAIRED = [(pr, sc, paper_no(sc)) for pr, sc in PAIRED]
CLUSTER = {"008":"E","009":"N","010":"O","011":"P","012":"O","013":"O","014":"Q","015":"R","016":"T","017":"W","018":"O","019":"Y","020":"S","021":"Z","023":"AG","024":"O","026":"O","028":"AJ","030":"AL","035":"AQ","036":"AR"}
def ni(new, revised, cb): return (new + 0.5 * revised) / (cb + new)
def cb_of(pr, sc): return sc.get("concepts_before_sealed", pr.get("concepts_before"))
cb = before["concepts_before"]; sealed_new = before["pred_new"]; sealed_new_iv = before["pred_new_interval80"]
sealed_rev = before["pred_revised"]; sealed_ni = before["pred_NI"]; sealed_ni_iv = before["pred_NI_interval80"]
sealed_axis_p = before["pred_axis_probability"]; sealed_lin = before["pred_links_internal"]; sealed_lx = before["pred_links_cross_cluster"]
ACT = dict(new=10, revised=0, axis=0, links_in=12, links_cross=2, questions_opened=4, questions_closed=0)
ALT = dict(new=9, revised=0, axis=0)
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
        out["links_note"] = "links not recomputed for the alternative filing; not scored"
    return out
headline = score(ACT); sensitivity = score(ALT, with_links=False)
a_ni = ni(ACT["new"], ACT["revised"], cb)
past_ni = [ni(sc["actual_new"], sc["actual_revised"], cb_of(pr, sc)) for pr, sc, _ in PAIRED]
past_new = [sc["actual_new"] for _, sc, _ in PAIRED]
past_axis = [1 if sc.get("actual_axis", sc.get("axis_opened")) else 0 for _, sc, _ in PAIRED]
SAMPLE_PRIOR = ["020","021","023","024","026","028","030","035","036"]
s_ni = [ni(sc["actual_new"], sc["actual_revised"], cb_of(pr, sc)) for pr, sc, pno in PAIRED if pno in SAMPLE_PRIOR]
s_new = [sc["actual_new"] for _, sc, pno in PAIRED if pno in SAMPLE_PRIOR]
s_axis = [a for a, (_, _, pno) in zip(past_axis, PAIRED) if pno in SAMPLE_PRIOR]
n2_ni = (0.064 + sum(s_ni)) / (1 + len(s_ni)); n2_new = (9.8 + sum(s_new)) / (1 + len(s_new))
n2_axis_p = (4/12 + sum(s_axis)) / (1 + len(s_axis))
same = [(pr, sc) for pr, sc, pno in PAIRED if CLUSTER.get(pno) == "O"]
cl_ni = sum(ni(sc["actual_new"], sc["actual_revised"], cb_of(pr, sc)) for pr, sc in same) / len(same)
cl_new = sum(sc["actual_new"] for _, sc in same) / len(same)
cl_axis = [1 if sc.get("actual_axis", sc.get("axis_opened")) else 0 for _, sc in same]
cl_axis_p = sum(cl_axis) / len(cl_axis)
n1_new = 0.05 * cb / 0.95
nulls = dict(
  N1=dict(ni=0.05, ni_abs_error=round(abs(0.05-a_ni),4), new=round(n1_new,2), new_abs_error=round(abs(n1_new-ACT["new"]),2), axis_p=0.05, axis_brier=round((0.05-ACT["axis"])**2,4)),
  N2=dict(ni=round(n2_ni,4), ni_abs_error=round(abs(n2_ni-a_ni),4), new=round(n2_new,2), new_abs_error=round(abs(n2_new-ACT["new"]),2), axis_p=round(n2_axis_p,4), axis_brier=round((n2_axis_p-ACT["axis"])**2,4), basis="protocol seeds (NI 0.064, count 9.8) updated with the prospective sample's scored actuals (020-036), as in score_p036.py"),
  N3=dict(ni=round(cl_ni,4), ni_abs_error=round(abs(cl_ni-a_ni),4), new=round(cl_new,2), new_abs_error=round(abs(cl_new-ACT["new"]),2), axis_p=round(cl_axis_p,4), axis_brier=round((cl_axis_p-ACT["axis"])**2,4), basis=f"same-cluster (O) past mean over the paired log: Papers 010, 012, 013, 018, 024, 026 (n={len(same)})"),
)
out = dict(paper="105", sample="post-sample (sample closed 12/12 at Paper 036, verdict FALSE)", stratum="cron",
  cluster_filed="O extended", concepts_before=cb, registry_before=before["registry_before"], registry_after=2590,
  sealed=dict(ni=sealed_ni, ni_interval_80=sealed_ni_iv, new=sealed_new, new_interval_80=sealed_new_iv, revised=sealed_rev, axis_prob=sealed_axis_p, links_internal=sealed_lin, links_cross=sealed_lx, questions_opened=before["pred_questions_opened"]),
  headline=headline, sensitivity_coarser=sensitivity,
  questions=dict(pred_opened=before["pred_questions_opened"], actual_opened=4, actual_closed=0),
  nulls=nulls,
  oracle=dict(pred_percent=before["pred_oracle_percent"], actual="hold at the standing ~62% (range 55-70), revised binning-reliability measure", note="ledger bookkeeping only — not evidence, enters no score"),
  where_the_estimate_was_wrong=[
    "Revision: foretold 1, came 0 — the seal priced a deepening of held ground as a disturbance of it; the validity condition filed as new machinery (1.2.1147/1148/1151) beside the held BH scrolls, changing no held claim. The standing phantom shape.",
    "New concepts: foretold 9, came 10 — the exact-calibrated threshold (1.2.1155) split out under the grain rule; the sensitivity line scores the fold (9 new, NI 9/1154).",
    "Nothing else moved: NI error 0.0005, both intervals covered, axis Brier 0.0025, links exact (12/2 vs 12/2 — recorded as filed, counted after filing; read as luck at n=1, not a repaired instrument), questions exact."])
json.dump(out, open(f"{HERE}/score_p105_output.json","w"), indent=1)
print(json.dumps(out, indent=1))
