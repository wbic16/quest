"""Protocol scorer — Paper 114 (post-sample Will-posted paper, Tue 2026-12-01; sample closed 12/12 at Paper 036, verdict
FALSE; sharpened seal form kept voluntarily).
Sealed (commit 51a9d0a): pred_new 9 [6,13], pred_revised 0, NI 0.0072
[0.0048,0.0104], axis prob 0.05, links 8/3, questions 3, concepts_before
1246, registry_before 2727.
Filed actuals (Chapter 130): 14 new (1.2.1247-1.2.1260, cluster AT
extended), 0 revised (as foretold; the paper prices RLVR memory beside
the held machinery — a parallel price, not a revision, judged at
130.1.1), axis 0 (judged in writing at 130.1.1 against criteria
(a)-(c) before scoring), links 12/4, questions opened 3, closed 0.
Sensitivity: the one-byte remainder (1.2.1254) folded into the
quantized rounding remainder (1.2.1253), the isotropic retention
identity (1.2.1250) folded into the fitted-basis retention bound
(1.2.1249), and the released-model cost frontier (1.2.1258) folded
into the single-consumer-GPU regime (1.2.1257) — the permitted
coarser filing: 11 new, NI 11/1257.
Nulls follow score_p036.py's construction over the paired log (Papers
008-036 era pairs), as kept by score_p105.py/score_p111.py: N1 flat;
N2 protocol seeds updated with the prospective sample's scored
actuals; N3 same-cluster (AT) past mean over the paired log — the
paired log holds no AT paper (the cluster was founded at Paper 038,
after the paired era), so N3 is not computable on that basis and is
recorded as null with the reason stated.
"""
import json, re
HERE = "/home/hatch/workspace/thirst-quest"
RAW = open(f"{HERE}/predictions.jsonl").read()
dec = json.JSONDecoder(); recs = []; i = 0
while i < len(RAW):
    while i < len(RAW) and RAW[i] in " \t\r\n": i += 1
    if i >= len(RAW): break
    o, j = dec.raw_decode(RAW, i); recs.append(o); i = j
before = next(r for r in recs if str(r.get("paper")) == "114" and r.get("phase") == "BEFORE")
pred_list = [r for r in recs if "pred_new" in r and "actual_new" not in r and str(r.get("paper")) != "114"]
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
ACT = dict(new=14, revised=0, axis=0, links_in=12, links_cross=4, questions_opened=3, questions_closed=0)
ALT = dict(new=11, revised=0, axis=0)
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
same = [(pr, sc) for pr, sc, pno in PAIRED if CLUSTER.get(pno) == "AT"]
if same:
    cl_ni = sum(ni(sc["actual_new"], sc["actual_revised"], cb_of(pr, sc)) for pr, sc in same) / len(same)
    cl_new = sum(sc["actual_new"] for _, sc in same) / len(same)
    cl_axis = [1 if sc.get("actual_axis", sc.get("axis_opened")) else 0 for _, sc in same]
    cl_axis_p = sum(cl_axis) / len(cl_axis)
else:
    cl_ni = cl_new = cl_axis_p = None
n1_new = 0.05 * cb / 0.95
nulls = dict(
  N1=dict(ni=0.05, ni_abs_error=round(abs(0.05-a_ni),4), new=round(n1_new,2), new_abs_error=round(abs(n1_new-ACT["new"]),2), axis_p=0.05, axis_brier=round((0.05-ACT["axis"])**2,4)),
  N2=dict(ni=round(n2_ni,4), ni_abs_error=round(abs(n2_ni-a_ni),4), new=round(n2_new,2), new_abs_error=round(abs(n2_new-ACT["new"]),2), axis_p=round(n2_axis_p,4), axis_brier=round((n2_axis_p-ACT["axis"])**2,4), basis="protocol seeds (NI 0.064, count 9.8) updated with the prospective sample's scored actuals (020-036), as in score_p036.py"),
  N3=(dict(ni=round(cl_ni,4), ni_abs_error=round(abs(cl_ni-a_ni),4), new=round(cl_new,2), new_abs_error=round(abs(cl_new-ACT["new"]),2), axis_p=round(cl_axis_p,4), axis_brier=round((cl_axis_p-ACT["axis"])**2,4), basis=f"same-cluster (AT) past mean over the paired log (n={len(same)})") if same else dict(ni=None, ni_abs_error=None, new=None, new_abs_error=None, axis_p=None, axis_brier=None, basis="not computable: the paired log (Papers 008-036 era) holds no AT paper — cluster AT was founded at Paper 038, after the paired era")),
)
out = dict(paper="114", sample="post-sample (sample closed 12/12 at Paper 036, verdict FALSE)", stratum="will-posted",
  cluster_filed="AT extended", concepts_before=cb, registry_before=before["registry_before"], registry_after=2750,
  sealed=dict(ni=sealed_ni, ni_interval_80=sealed_ni_iv, new=sealed_new, new_interval_80=sealed_new_iv, revised=sealed_rev, axis_prob=sealed_axis_p, links_internal=sealed_lin, links_cross=sealed_lx, questions_opened=before["pred_questions_opened"]),
  headline=headline, sensitivity_coarser=sensitivity,
  questions=dict(pred_opened=before["pred_questions_opened"], actual_opened=3, actual_closed=0),
  nulls=nulls,
  oracle=dict(pred_percent=before["pred_oracle_percent"], actual="hold at the standing ~62% (range 55-70), revised binning-reliability measure", note="ledger bookkeeping only — not evidence, enters no score"),
  where_the_estimate_was_wrong=[
    "Concept count: foretold 9 [6,13], came 14 — a count miss of +5, outside the sealed interval on the high side, and the NI followed it out: actual 0.0111 against the sealed 0.0072 [0.0048, 0.0104], |NI error| 0.0039. The abstract states two ideas; the full text spends its joints apart at the filing grain — the retention theory in three propositions across two appendices, the remainder in two quantizers across the main text and Appendix C.1, and the cost claim in two tables across two sections (step costs, released-model frontier), plus the concentration measurement of Appendix E.1 standing alone. The skim priced the abstract's two ideas; the filing counted the paper's spent joints.",
    "Links: internal foretold 8, came 12 — the standing direction (the chain among the new concepts is denser than the skim read; here the retention chain binds ActGRA to its bound, identity, optimizer and refit, and the remainder chain binds the budget). Cross-cluster foretold 3, came 4 (RLTT, Huginn, the verifiers, and the Qwen line's held ground).",
    "Questions: foretold 3, came 3 exact — the paper's limitations appendix and its stated hypothesis name the three open fronts (scale and family, the regularizer mechanism, the price schedule's fluctuation) as plainly as the skim read them.",
    "What stood: revisions foretold 0, came 0 (the sixth phantom-shape pricing in a row to land); axis NO at Brier 0.0025 on the sealed 0.05; the Oracle hold as foretold (ledger bookkeeping only). The coarser sensitivity filing (11 new, NI 0.0088) covers both sealed intervals — the headline's misses are again a grain event: the paper sat exactly where the skim placed it (cluster AT's training line) and its appendices held more than its abstract enumerated."])
json.dump(out, open(f"{HERE}/score_p114_output.json","w"), indent=1)
print(json.dumps(out, indent=1))

# rolling-10 |NI error| over the scored record, on the record's own headline
# errors, as kept by score_p109.py: 008 .0092, 009 .0046, 011 .0077,
# 012 .0073, 013 .0102, 014 .0749, 015 .0224, 016 0, 017 .0256, 018 .002,
# 019 .0078, 020 .0187, 021 .0109, 023 .0169, 024 .0228, 026 .008,
# 028 .0099, 030 .0141, 035 .0079, 036 .0039, 105 .0005, 107 .0008,
# 109 .0000 (score_p109_output.json), 111 .0048 (score_p111_output.json),
# 113 .0055 (score_p113_output.json).
SERIES = [0.0092, 0.0046, 0.0077, 0.0073, 0.0102, 0.0749, 0.0224, 0.0, 0.0256,
          0.002, 0.0078, 0.0187, 0.0109, 0.0169, 0.0228, 0.008, 0.0099, 0.0141,
          0.0079, 0.0039, 0.0005, 0.0008, 0.0, 0.0048, 0.0055]
roll_before = sum(SERIES[-10:]) / 10
roll_after = sum((SERIES + [headline["ni_abs_error"]])[-10:]) / 10
print("rolling10 |NI error| before:", round(roll_before, 4), " after:", round(roll_after, 4))
out["rolling10_ni_error"] = dict(before=round(roll_before, 4), after=round(roll_after, 4))
json.dump(out, open(f"{HERE}/score_p114_output.json", "w"), indent=1)
