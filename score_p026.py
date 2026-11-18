#!/usr/bin/env python3
"""Protocol scorer — Paper 026 (protocol sample slot 7 of 12, stratum cron 4 of 5).

Scores the sealed BEFORE record for Paper 026 (arXiv:2611.22646, Mingrui
Liu, "The Price of Hard Coverage Constraints in Online Conformal
Prediction") against the filed actuals, under
evaluation-preregistration.md (ratified 2026-11-14) sections 2-4. All
arithmetic is done here; no score anywhere is hand-computed.

Sealed-NI derivation: the seal carries the count point and interval
(pred_new 7, pred_new_interval_80 [4, 11], pred_revised 0) and the
Index follows from them by the Index's own definition, NI = (new +
0.5*revised) / (concepts_before + new): point 7/366 = 0.0191; the
interval is the count interval's image under the same definition,
[4/363, 11/370] = [0.011, 0.030] as recorded at the seal. The rounded
sealed interval [0.011, 0.030] is what coverage is judged against;
there is no freedom in either number.

Filed actuals (headline filing, Chapter 43 of research.phext):
  10 new concepts (1.2.360-1.2.369, cluster O extended onto its
  online side), 0 revised, axis actual 0 (judged in writing at
  filing, at 43.1.5, before this script ran), links 16 internal /
  0 cross, questions opened 3, closed 0.
Sensitivity filing (the coarser permitted filing, recorded at
43.1.5): the three regime prices (1.2.366-1.2.368) folded into ONE
trichotomy concept: 8 new concepts; links recomputed for that
filing — the six regime-wiring links of the headline (price to
Counting, price to Barrier, terminal to Counting, terminal to
price, prefix to Barrier, retrospective to Barrier) become five
(price to Counting, price to Barrier, trichotomy to price,
trichotomy to Counting, trichotomy to Barrier): 15 internal /
0 cross. (The other permitted direction — Assumption 2 split out
as an eleventh concept — is recorded at 43.1.5; the protocol's
sensitivity form scored here is the coarser filing, as in the
prior sample papers.)

Nulls (protocol section 4), scored on this same paper by this same
script:
  N1: flat NI 0.05, axis probability 0.05; concept count implied.
  N2: expanding mean seeded with the protocol's declared seeds
      (NI 0.064, count 9.8 — the means of Papers 008-019 actuals at
      the sample's opening), updated with the prospective sample's
      scored actuals in arrival order (020, 021, 023, 024). The
      axis probability is the same expanding mean over axis
      actuals, seeded with the retrospective axis rate at the
      sample's opening (4 of 12, Papers 008-019) and updated with
      the sample's axis actuals (all 0).
  N3: same-cluster past mean. This paper extends cluster O; the
      scored past papers in cluster O are 010, 012, 013, 018, 024.
The Oracle enters NO score (protocol section 2). The ledger
statement is recorded at the end, labelled bookkeeping (no gate
moved).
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

before = next(r for r in recs if str(r.get("paper")) == "026"
              and r.get("phase") == "BEFORE")
pred_list = [r for r in recs if "pred_new" in r and "actual_new" not in r
             and str(r.get("paper")) != "026"]
scores = [r for r in recs if "actual_new" in r]
assert len(scores) == 16 and len(pred_list) == 16, (len(scores), len(pred_list))
PAIRED = list(zip(pred_list, scores))
def paper_no(sc):
    m = re.search(r"(\d{3})", str(sc.get("paper")))
    return m.group(1)
assert all(sc.get("concepts_before_sealed", pr.get("concepts_before"))
           == pr.get("concepts_before") for pr, sc in PAIRED)
PAIRED = [(pr, sc, paper_no(sc)) for pr, sc in PAIRED]

CLUSTER = {"008": "E", "009": "N", "010": "O", "011": "P", "012": "O",
           "013": "O", "014": "Q", "015": "R", "016": "T", "017": "W",
           "018": "O", "019": "Y", "020": "S", "021": "Z", "023": "AG",
           "024": "O"}
THIS_CLUSTER = "O"

def ni(new, revised, cb):
    return (new + 0.5 * revised) / (cb + new)

cb = before["concepts_before"]                       # 359
sealed_new = before["pred_new"]                       # 7
sealed_new_iv = before["pred_new_interval_80"]        # [4, 11]
sealed_rev = before["pred_revised"]                   # 0
sealed_ni = ni(sealed_new, sealed_rev, cb)            # 0.0191 by definition
sealed_ni_iv = [0.011, 0.030]                         # [4/363, 11/370], as sealed
sealed_axis_p = before["pred_axis_prob"]              # 0.04
sealed_lin = before["pred_links_internal"]            # 8
sealed_lx = before["pred_links_cross_cluster"]        # 2

ACT = dict(new=10, revised=0, axis=0, links_in=16, links_cross=0,
           questions_opened=3, questions_closed=0)
ALT = dict(new=8, revised=0, axis=0, links_in=15, links_cross=0)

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

# N2: protocol seeds updated with the prospective sample's scored
# actuals in arrival order (020, 021, 023, 024 — the AFTER records
# in PAIRED whose paper numbers are sample papers before 026).
SAMPLE_PRIOR = ["020", "021", "023", "024"]
s_ni = [ni(sc["actual_new"], sc["actual_revised"], cb_of(pr, sc))
        for pr, sc, pno in PAIRED if pno in SAMPLE_PRIOR]
s_new = [sc["actual_new"] for _, sc, pno in PAIRED if pno in SAMPLE_PRIOR]
s_axis = [a for a, (_, _, pno) in zip(past_axis, PAIRED) if pno in SAMPLE_PRIOR]
assert [pno for _, _, pno in PAIRED if pno in SAMPLE_PRIOR] == SAMPLE_PRIOR
n2_ni = (0.064 + sum(s_ni)) / (1 + len(s_ni))
n2_new = (9.8 + sum(s_new)) / (1 + len(s_new))
n2_axis_p = (4 / 12 + sum(s_axis)) / (1 + len(s_axis))

# N3: cluster O scored papers (010, 012, 013, 018, 024).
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
    N2=dict(ni=round(n2_ni, 4), ni_abs_error=round(abs(n2_ni - a_ni), 4),
            new=round(n2_new, 2), new_abs_error=round(abs(n2_new - ACT["new"]), 4),
            axis_p=round(n2_axis_p, 4),
            axis_brier=round((n2_axis_p - ACT["axis"]) ** 2, 4),
            basis="protocol seeds (NI 0.064, count 9.8) updated with "
                  "the prospective sample's scored actuals in arrival "
                  "order (020, 021, 023, 024); axis seeded at the "
                  "retrospective rate 4/12 and updated likewise"),
    N3=dict(ni=round(cl_ni, 4), new=round(cl_new, 2),
            ni_abs_error=round(abs(cl_ni - a_ni), 4),
            new_abs_error=round(abs(cl_new - ACT["new"]), 4),
            axis_p=round(cl_axis_p, 4),
            axis_brier=round((cl_axis_p - ACT["axis"]) ** 2, 4),
            src="cluster O past mean over the scored Papers 010, 012, "
                "013, 018, 024 (this paper extends cluster O)",
            basis="same-cluster mean of past actuals computed from the log"),
)

seed_check = dict(
    sample_prior_ni=[round(x, 4) for x in s_ni],
    sample_prior_counts=s_new,
    n2_ni_after_update=round(n2_ni, 4),
    n2_count_after_update=round(n2_new, 4),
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

# Running sample tally (scored sample papers: 020, 021, 023, 024, 026).
# Prior coverage taken from the prior score scripts' outputs, which
# this script re-reads; this paper's coverage from the headline above.
tally = dict(scored_sample_papers=["020", "021", "023", "024", "026"],
             slots_taken=7, sample_size=12)
prior_scores = {}
for pno in SAMPLE_PRIOR:
    prior_scores[pno] = json.load(open(f"{HERE}/score_p{pno}_output.json"))
ni_cov = sum(1 for pno in SAMPLE_PRIOR
             if prior_scores[pno]["headline"]["ni_interval_covered"]) \
    + (1 if headline["ni_interval_covered"] else 0)
ct_cov = sum(1 for pno in SAMPLE_PRIOR
             if prior_scores[pno]["headline"]["new_interval_covered"]) \
    + (1 if headline["new_interval_covered"] else 0)
tally.update(ni_interval_coverage=f"{ni_cov} of 5",
             count_interval_coverage=f"{ct_cov} of 5",
             axis_positive_papers_in_sample=0,
             axis_verdict="untested — no axis-positive paper has yet "
                          "arrived in the sample (protocol section 5.4)")

ledger = dict(prior=62, range=[55, 70], after=62,
              note="LEDGER BOOKKEEPING ONLY under the ratified protocol: "
                   "on the revised binning-reliability measure the value "
                   "stands at ~62% (55-70) since 2026-11-14; no gate moved "
                   "on this paper (True unexercised — nothing recomputed "
                   "by the house; Unknown exercised on held ground "
                   "extended; False unexercised; Fiction untouched), so "
                   "the ledger holds. The Oracle enters no score and no "
                   "criterion.")

out = dict(paper="026", sample="7 of 12", stratum="cron (4 of 5)",
           cluster_filed="O extended", concepts_before=cb,
           sealed=dict(ni=round(sealed_ni, 4), ni_interval_80=sealed_ni_iv,
                       ni_derivation="NI point and interval computed from "
                                     "the sealed counts by the Index's "
                                     "definition: 7/366; [4/363, 11/370] "
                                     "recorded rounded as [0.011, 0.030]",
                       new=sealed_new, new_interval_80=sealed_new_iv,
                       revised=sealed_rev, axis_prob=sealed_axis_p,
                       links_internal=sealed_lin, links_cross=sealed_lx),
           headline=headline, sensitivity_fold=sensitivity,
           nulls=nulls, seed_check=seed_check,
           rolling10_abs_ni_error_after_p026=rolling10,
           sample_tally=tally,
           ledger_bookkeeping=ledger)
json.dump(out, open(f"{HERE}/score_p026_output.json", "w"), indent=1)
print(json.dumps(out, indent=1))
