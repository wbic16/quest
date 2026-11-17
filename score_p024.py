#!/usr/bin/env python3
"""Protocol scorer — Paper 024 (protocol sample slot 5 of 12, stratum cron 3 of 5).

Scores the sealed BEFORE record for Paper 024 (arXiv:2611.21509, Ryan Lim,
"Almost Controlled: The FDR of Benjamini-Hochberg on Weighted Conformal
p-Values") against the filed actuals, under evaluation-preregistration.md
(ratified 2026-11-14) sections 2-4. All arithmetic is done here; no score
anywhere is hand-computed.

Sealed-NI derivation: the seal carries the count point and interval
(pred_new 8, pred_new_interval_80 [5, 12], pred_revised 0) and the Index
follows from them by the Index's own definition, NI = (new + 0.5*revised)
/ (concepts_before + new): point 8/335 = 0.0239; the interval is the count
interval's image under the same definition, [5/332, 12/339] = [0.0151,
0.0354], recorded in the seal's chapter recital rounded as [0.015, 0.035].
The rounded sealed interval [0.015, 0.035] is what coverage is judged
against; there is no freedom in either number.

Filed actuals (headline filing, Chapter 41 of research.phext):
  16 new concepts (1.2.328-1.2.343, cluster O extended), 0 revised,
  axis actual 0 (judged in writing at filing, at 41.1.5, before this
  script ran), links 14 internal / 6 cross, questions opened 3, closed 0.
Sensitivity filing (the rule-permitted folds recorded at 41.1.5):
  the counterexample pair as one concept, the Poisson-limit model folded
  into the sharpness, the fixed-distribution excess folded into the
  sharpness, the envelope folded into the deflated level:
  12 new concepts, links 11 internal / 6 cross.

Nulls (protocol section 4), scored on this same paper by this same
script, over the fifteen previously scored papers (008-021 and 023):
  N1: flat NI 0.05, axis probability 0.05; concept count implied.
  N2: expanding mean of past actuals (008-021, 023).
  N3: same-cluster past mean. This paper extends cluster O; the scored
      past papers in cluster O are 010, 012, 013, 018.
The Oracle enters NO score (protocol section 2). The ledger statement
is recorded at the end, labelled bookkeeping (no gate moved).
"""
import json, re

HERE = "/home/hatch/workspace/thirst-quest"

RAW = open(f"{HERE}/predictions.jsonl").read()
dec = json.JSONDecoder(); recs = []; i = 0
while i < len(RAW):
    while i < len(RAW) and RAW[i] in " \t\r\n":
        i += 1
    if i >= len(RAW):
        break
    o, j = dec.raw_decode(RAW, i); recs.append(o); i = j

before = next(r for r in recs if str(r.get("paper")) == "024"
              and r.get("phase") == "BEFORE")
pred_list = [r for r in recs if "pred_new" in r and "actual_new" not in r
             and str(r.get("paper")) != "024"]
scores = [r for r in recs if "actual_new" in r]
assert len(scores) == 15 and len(pred_list) == 15, (len(scores), len(pred_list))
PAIRED = list(zip(pred_list, scores))
# Pairing is by log order; verify it by the concepts_before chain, and
# take each past paper's number from its AFTER record (whose paper
# field is a title string for Papers 008-016, a bare number later).
def paper_no(sc):
    m = re.search(r"(\d{3})", str(sc.get("paper")))
    return m.group(1)
assert all(sc.get("concepts_before_sealed", pr.get("concepts_before"))
           == pr.get("concepts_before") for pr, sc in PAIRED)
PAIRED = [(pr, sc, paper_no(sc)) for pr, sc in PAIRED]

CLUSTER = {"008": "E", "009": "N", "010": "O", "011": "P", "012": "O",
           "013": "O", "014": "Q", "015": "R", "016": "T", "017": "W",
           "018": "O", "019": "Y", "020": "S", "021": "Z", "023": "AG"}
THIS_CLUSTER = "O"

def ni(new, revised, cb):
    return (new + 0.5 * revised) / (cb + new)

cb = before["concepts_before"]                       # 327
sealed_new = before["pred_new"]                       # 8
sealed_new_iv = before["pred_new_interval_80"]        # [5, 12]
sealed_rev = before["pred_revised"]                   # 0
sealed_ni = ni(sealed_new, sealed_rev, cb)            # 0.0239 by definition
sealed_ni_iv = [0.015, 0.035]                         # count interval's image, as sealed/recited
sealed_axis_p = before["pred_axis_prob"]              # 0.05
sealed_lin = before["pred_links_internal"]            # 7
sealed_lx = before["pred_links_cross_cluster"]        # 4

ACT = dict(new=16, revised=0, axis=0, links_in=14, links_cross=6,
           questions_opened=3, questions_closed=0)
ALT = dict(new=12, revised=0, axis=0, links_in=11, links_cross=6)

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
           for pr, sc, _ in PAIRED]
past_new = [sc["actual_new"] for _, sc, _ in PAIRED]
past_axis = [1 if sc.get("actual_axis", sc.get("axis_opened")) else 0
             for _, sc, _ in PAIRED]
exp_ni = sum(past_ni) / len(past_ni)
exp_new = sum(past_new) / len(past_new)
exp_axis_p = sum(past_axis) / len(past_axis)
same = [k for k, (_, _, pno) in enumerate(PAIRED)
        if CLUSTER.get(pno) == THIS_CLUSTER]
cl_ni = sum(past_ni[k] for k in same) / len(same)
cl_new = sum(past_new[k] for k in same) / len(same)
cl_axis_p = sum(past_axis[k] for k in same) / len(same)

n1_new = 0.05 * cb / 0.95
nulls = dict(
    N1=dict(ni=0.05, ni_abs_error=round(abs(0.05 - a_ni), 4),
            new=round(n1_new, 2), new_abs_error=round(abs(n1_new - ACT["new"]), 4),
            axis_p=0.05, axis_brier=round((0.05 - ACT["axis"]) ** 2, 4)),
    N2=dict(ni=round(exp_ni, 4), ni_abs_error=round(abs(exp_ni - a_ni), 4),
            new=round(exp_new, 2), new_abs_error=round(abs(exp_new - ACT["new"]), 4),
            axis_p=round(exp_axis_p, 4),
            axis_brier=round((exp_axis_p - ACT["axis"]) ** 2, 4),
            basis="expanding mean of past actuals (Papers 008-021, 023) "
                  "computed from the log"),
    N3=dict(ni=round(cl_ni, 4), new=round(cl_new, 2),
            ni_abs_error=round(abs(cl_ni - a_ni), 4),
            new_abs_error=round(abs(cl_new - ACT["new"]), 4),
            axis_p=round(cl_axis_p, 4),
            axis_brier=round((cl_axis_p - ACT["axis"]) ** 2, 4),
            src="cluster O past mean over the scored Papers 010, 012, "
                "013, 018 (this paper extends cluster O)",
            basis="same-cluster mean of past actuals computed from the log"),
)

seed_check = dict(
    expanding_mean_ni_p008_p023=round(exp_ni, 4),
    expanding_mean_count_p008_p023=round(exp_new, 4),
    cluster_O_mean_ni=round(cl_ni, 4),
    cluster_O_mean_count=round(cl_new, 4),
    cluster_O_papers=[PAIRED[k][2] for k in same],
    past_axis_openings=f"{sum(past_axis)} of {len(past_axis)}",
)

past_errs = []
for pr, sc, _ in PAIRED:
    c = cb_of(pr, sc)
    p_ni = ni(pr["pred_new"], pr["pred_revised"], c)
    past_errs.append(abs(p_ni - ni(sc["actual_new"], sc["actual_revised"], c)))
window = (past_errs + [headline["ni_abs_error"]])[-10:]
rolling10 = round(sum(window) / len(window), 4)

ledger = dict(prior=62, range=[55, 70], after=62,
              note="LEDGER BOOKKEEPING ONLY under the ratified protocol: "
                   "on the revised binning-reliability measure the value "
                   "stands at ~62% (55-70) since 2026-11-14; no gate moved "
                   "on this paper (the refuted guarantee was never held "
                   "by the tracker, so the False gate is unexercised; "
                   "one claim carried True by house verification), so "
                   "the ledger holds. The Oracle enters no score and no "
                   "criterion.")

out = dict(paper="024", sample="5 of 12", stratum="cron (3 of 5)",
           cluster_filed="O extended", concepts_before=cb,
           sealed=dict(ni=round(sealed_ni, 4), ni_interval_80=sealed_ni_iv,
                       ni_derivation="NI point and interval computed from "
                                     "the sealed counts by the Index's "
                                     "definition: 8/335; [5/332, 12/339] "
                                     "recorded rounded as [0.015, 0.035]",
                       new=sealed_new, new_interval_80=sealed_new_iv,
                       revised=sealed_rev, axis_prob=sealed_axis_p,
                       links_internal=sealed_lin, links_cross=sealed_lx),
           headline=headline, sensitivity_fold=sensitivity,
           nulls=nulls, seed_check=seed_check,
           rolling10_abs_ni_error_after_p024=rolling10,
           ledger_bookkeeping=ledger)
json.dump(out, open(f"{HERE}/score_p024_output.json", "w"), indent=1)
print(json.dumps(out, indent=1))
