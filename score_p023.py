#!/usr/bin/env python3
"""Protocol scorer — Paper 023 (protocol sample slot 4 of 12, stratum cron 2 of 5).

Scores the sealed BEFORE record for Paper 023 (arXiv:2611.17884) against
the filed actuals, under evaluation-preregistration.md (ratified
2026-11-14) sections 2-4. All arithmetic is done here; no score anywhere
is hand-computed.

Slot note: Paper 022 (fiction, Will-posted) was counted in the test as
sample slot 3 of 12 without a seal, so it carries no score and enters no
null; this paper is slot 4 of 12. The seal's metadata line said "3 of
12" — corrected here and in the AFTER record; no sealed quantity is
affected.

Filed actuals (headline filing, Chapter 39 of research.phext):
  14 new concepts (1.2.303-1.2.316, cluster AG founded), 0 revised,
  axis actual 0 (judged in writing at filing, before this script ran),
  links 19 internal / 6 cross, questions opened 3, closed 0.
Sensitivity filing (the two rule-permitted folds recorded in the AFTER
record): fold the footprint audit (1.2.307) into the one-individual
model (1.2.306) and the rank bound (1.2.316) into the realization in V
(1.2.315): 12 new concepts, links 17 internal / 6 cross.

Nulls (protocol section 4), scored on this same paper by this same
script, over the fourteen previously scored papers (008-021):
  N1: flat NI 0.05, axis probability 0.05; concept count implied.
  N2: expanding mean of past actuals (008-021).
  N3: same-cluster past mean. Paper 023 founds cluster AG; no scored
      past paper sits in cluster AG, so N3 falls back to the global
      expanding mean, per protocol.
The Oracle enters NO score (protocol section 2). The ledger statement
is recorded at the end, labelled bookkeeping, on the revised
binning-reliability measure (no gate moved).
"""
import json

HERE = "/home/hatch/workspace/thirst-quest"

RAW = open(f"{HERE}/predictions.jsonl").read()
dec = json.JSONDecoder(); recs = []; i = 0
while i < len(RAW):
    while i < len(RAW) and RAW[i] in " \t\r\n":
        i += 1
    if i >= len(RAW):
        break
    o, j = dec.raw_decode(RAW, i); recs.append(o); i = j

before = next(r for r in recs if str(r.get("paper")) == "023"
              and r.get("phase") == "BEFORE")
pred_list = [r for r in recs if "pred_new" in r and "actual_new" not in r
             and str(r.get("paper")) != "023"]
scores = [r for r in recs if "actual_new" in r]
assert len(scores) == 14 and len(pred_list) == 14, (len(scores), len(pred_list))
PAIRED = list(zip(pred_list, scores))

CLUSTER = {"008": "E", "009": "N", "010": "O", "011": "P", "012": "O",
           "013": "O", "014": "Q", "015": "R", "016": "T", "017": "W",
           "018": "O", "019": "Y", "020": "S", "021": "Z"}
THIS_CLUSTER = "AG"

def ni(new, revised, cb):
    return (new + 0.5 * revised) / (cb + new)

cb = before["concepts_before"]                       # 302
sealed_ni = before["pred_ni"]                         # 0.0274
sealed_ni_iv = before["pred_ni_interval_80"]          # [0.016, 0.037]
sealed_new = before["pred_new"]                       # 8
sealed_new_iv = before["pred_new_interval_80"]        # [5, 11]
sealed_rev = before["pred_revised"]                   # 1
sealed_axis_p = before["pred_axis_prob"]              # 0.12
sealed_lin = before["pred_links_internal"]            # 9
sealed_lx = before["pred_links_cross_cluster"]        # 5

ACT = dict(new=14, revised=0, axis=0, links_in=19, links_cross=6,
           questions_opened=3, questions_closed=0)
ALT = dict(new=12, revised=0, axis=0, links_in=17, links_cross=6)

def score(filing):
    a_ni = ni(filing["new"], filing["revised"], cb)
    return dict(
        actual_ni=round(a_ni, 4),
        ni_abs_error=round(abs(a_ni - sealed_ni), 4),
        ni_interval_covered=sealed_ni_iv[0] <= a_ni <= sealed_ni_iv[1],
        new_signed_error=filing["new"] - sealed_new,
        new_abs_error=abs(filing["new"] - sealed_new),
        new_interval_covered=sealed_new_iv[0] <= filing["new"] <= sealed_new_iv[1],
        revised_hit=filing["revised"] == sealed_rev,
        axis_brier=round((sealed_axis_p - filing["axis"]) ** 2, 4),
        links_in_error=filing["links_in"] - sealed_lin,
        links_cross_error=filing["links_cross"] - sealed_lx,
    )

headline = score(ACT)
sensitivity = score(ALT)

a_ni = ni(ACT["new"], ACT["revised"], cb)

def cb_of(pr, sc):
    return sc.get("concepts_before_sealed", pr.get("concepts_before"))

past_ni = [ni(sc["actual_new"], sc["actual_revised"], cb_of(pr, sc))
           for pr, sc in PAIRED]
past_new = [sc["actual_new"] for _, sc in PAIRED]
past_axis = [1 if sc.get("actual_axis", sc.get("axis_opened")) else 0
             for _, sc in PAIRED]
exp_ni = sum(past_ni) / len(past_ni)
exp_new = sum(past_new) / len(past_new)
exp_axis_p = sum(past_axis) / len(past_axis)
same = [k for k, (_, sc) in enumerate(PAIRED)
        if CLUSTER.get(str(sc.get("paper"))) == THIS_CLUSTER]

n1_new = 0.05 * cb / 0.95
nulls = dict(
    N1=dict(ni=0.05, ni_abs_error=round(abs(0.05 - a_ni), 4),
            new=round(n1_new, 2), new_abs_error=round(abs(n1_new - ACT["new"]), 4),
            axis_p=0.05, axis_brier=round((0.05 - ACT["axis"]) ** 2, 4)),
    N2=dict(ni=round(exp_ni, 4), ni_abs_error=round(abs(exp_ni - a_ni), 4),
            new=round(exp_new, 2), new_abs_error=round(abs(exp_new - ACT["new"]), 4),
            axis_p=round(exp_axis_p, 4),
            axis_brier=round((exp_axis_p - ACT["axis"]) ** 2, 4),
            basis="expanding mean of past actuals (Papers 008-021) "
                  "computed from the log; the protocol's declared seeds "
                  "(NI 0.064, count 9.8) are this mean's value over "
                  "Papers 008-019 at the sample's opening"),
    N3=dict(ni=round(exp_ni, 4), new=round(exp_new, 2),
            ni_abs_error=round(abs(exp_ni - a_ni), 4),
            new_abs_error=round(abs(exp_new - ACT["new"]), 4),
            axis_p=round(exp_axis_p, 4),
            axis_brier=round((exp_axis_p - ACT["axis"]) ** 2, 4),
            src="fallback-global: no scored past paper sits in "
                "cluster AG (founded by this paper), so the global "
                "expanding mean stands",
            basis="expanding mean of past actuals computed from the log"),
)

seed_check = dict(
    expanding_mean_ni_p008_p021=round(exp_ni, 4),
    expanding_mean_count_p008_p021=round(exp_new, 4),
    past_axis_openings=f"{sum(past_axis)} of {len(past_axis)}",
)

past_errs = []
for pr, sc in PAIRED:
    c = cb_of(pr, sc)
    p_ni = ni(pr["pred_new"], pr["pred_revised"], c)
    past_errs.append(abs(p_ni - ni(sc["actual_new"], sc["actual_revised"], c)))
window = (past_errs + [headline["ni_abs_error"]])[-10:]
rolling10 = round(sum(window) / len(window), 4)

ledger = dict(prior=62, range=[55, 70], after=62,
              note="LEDGER BOOKKEEPING ONLY under the ratified protocol: "
                   "on the revised binning-reliability measure the value "
                   "stands at ~62% (55-70) since 2026-11-14; no gate moved "
                   "on this paper (True and Unknown exercised on held "
                   "ground; False unexercised; Fiction untouched), so the "
                   "ledger holds. The Oracle enters no score and no "
                   "criterion.")

out = dict(paper="023", sample="4 of 12 (slot 3 was Paper 022, Will-posted, without a seal)",
           stratum="cron (2 of 5)",
           cluster_filed="AG founded", concepts_before=cb,
           sealed=dict(ni=sealed_ni, ni_interval_80=sealed_ni_iv,
                       new=sealed_new, new_interval_80=sealed_new_iv,
                       revised=sealed_rev, axis_prob=sealed_axis_p,
                       links_internal=sealed_lin, links_cross=sealed_lx),
           headline=headline, sensitivity_fold=sensitivity,
           nulls=nulls, seed_check=seed_check,
           rolling10_abs_ni_error_after_p023=rolling10,
           ledger_bookkeeping=ledger)
json.dump(out, open(f"{HERE}/score_p023_output.json", "w"), indent=1)
print(json.dumps(out, indent=1))
