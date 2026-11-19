#!/usr/bin/env python3
"""Protocol scorer — Paper 028 (protocol sample slot 9 of 12, stratum cron 5 of 5).

Scores the sealed BEFORE record for Paper 028 (arXiv:2611.24246, Nguyen
& Vogiatzi, "Quadratic Convexity for Closed and Free Boundary High
Codimension Mean Curvature Flow") against the filed actuals, under
evaluation-preregistration.md (ratified 2026-11-14) sections 2-4. All
arithmetic is done here; no score anywhere is hand-computed.

Sealed-NI derivation: the seal carries the count point and interval
(pred_new 9, pred_new_interval_80 [5, 14], pred_revised 0) and the
Index follows from them by the Index's own definition, NI = (new +
0.5*revised) / (concepts_before + new): point 9/390 = 0.0231; the
interval is the count interval's image under the same definition,
[5/386, 14/395] = [0.0130, 0.0354] recorded rounded at the seal as
[0.013, 0.035]. The rounded sealed interval is what coverage is
judged against; there is no freedom in either number.

Filed actuals (headline filing, Chapter 45 of research.phext):
  13 new concepts (1.2.382-1.2.394, cluster AJ extended), 0 revised,
  axis actual 0 (judged in writing at filing, at 45.1.5, before this
  script ran), links 17 internal / 0 cross, questions opened 4,
  closed 0.
Sensitivity filings (the permitted alternatives, recorded at 45.1.5):
  the coarser grain (the instrument concepts 1.2.390/392/393 folded
  into their theorems and the sharpness products folded into the
  admission concept): 9 new concepts, NI 9/390 = 0.0231; and the
  finer split (preservation filed per theatre): 14 new concepts,
  NI 14/395 = 0.0354. Links were not recomputed for either
  alternative in the delta record, so no link errors are scored for
  the sensitivity lines — stated here, not filled in.

Nulls (protocol section 4), scored on this same paper by this same
script:
  N1: flat NI 0.05, axis probability 0.05; concept count implied.
  N2: expanding mean seeded with the protocol's declared seeds
      (NI 0.064, count 9.8 — the means of Papers 008-019 actuals at
      the sample's opening), updated with the prospective sample's
      scored actuals in arrival order (020, 021, 023, 024, 026). The
      axis probability is the same expanding mean over axis
      actuals, seeded with the retrospective axis rate at the
      sample's opening (4 of 12, Papers 008-019) and updated with
      the sample's axis actuals (all 0).
  N3: same-cluster past mean, global-mean fallback (protocol
      section 4, as in the evaluation). This paper extends cluster
      AJ; the only prior AJ paper is Paper 027, a Will-posted
      filing that carries no seal and no score, so no scored
      same-cluster past exists and N3 falls back to the global
      mean of all past actuals in the log (Papers 008-026 paired
      records).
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

before = next(r for r in recs if str(r.get("paper")) == "028"
              and r.get("phase") == "BEFORE")
pred_list = [r for r in recs if "pred_new" in r and "actual_new" not in r
             and str(r.get("paper")) != "028"]
scores = [r for r in recs if "actual_new" in r]
assert len(scores) == 17 and len(pred_list) == 17, (len(scores), len(pred_list))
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
           "024": "O", "026": "O"}
THIS_CLUSTER = "AJ"

def ni(new, revised, cb):
    return (new + 0.5 * revised) / (cb + new)

cb = before["concepts_before"]                       # 381
sealed_new = before["pred_new"]                       # 9
sealed_new_iv = before["pred_new_interval_80"]        # [5, 14]
sealed_rev = before["pred_revised"]                   # 0
sealed_ni = ni(sealed_new, sealed_rev, cb)            # 0.0231 by definition
sealed_ni_iv = before["pred_NI_interval_80"]          # [0.013, 0.035], as sealed
sealed_axis_p = before["pred_axis_prob"]              # 0.05
sealed_lin = before["impact"]["pred_links_in"]        # 12
sealed_lx = before["impact"]["pred_links_cross"]      # 2

ACT = dict(new=13, revised=0, axis=0, links_in=17, links_cross=0,
           questions_opened=4, questions_closed=0)
ALT_COARSE = dict(new=9, revised=0, axis=0)
ALT_FINE = dict(new=14, revised=0, axis=0)

def score(filing, with_links=True):
    a_ni = ni(filing["new"], filing["revised"], cb)
    out = dict(
        actual_new=filing["new"],
        actual_ni=round(a_ni, 4),
        ni_abs_error=round(abs(a_ni - sealed_ni), 4),
        ni_interval_covered=sealed_ni_iv[0] <= a_ni <= sealed_ni_iv[1],
        new_signed_error=filing["new"] - sealed_new,
        new_abs_error=abs(filing["new"] - sealed_new),
        new_interval_covered=sealed_new_iv[0] <= filing["new"] <= sealed_new_iv[1],
        revised_hit=filing["revised"] == sealed_rev,
        axis_brier=round((sealed_axis_p - filing["axis"]) ** 2, 4),
    )
    if with_links:
        out["links_in_error"] = filing["links_in"] - sealed_lin
        out["links_cross_error"] = filing["links_cross"] - sealed_lx
    else:
        out["links_note"] = ("links not recomputed for this filing in "
                             "the delta record; not scored")
    return out

headline = score(ACT)
sensitivity_coarser = score(ALT_COARSE, with_links=False)
sensitivity_finer = score(ALT_FINE, with_links=False)

a_ni = ni(ACT["new"], ACT["revised"], cb)

def cb_of(pr, sc):
    return sc.get("concepts_before_sealed", pr.get("concepts_before"))

past_ni = [ni(sc["actual_new"], sc["actual_revised"], cb_of(pr, sc))
           for pr, sc, _ in PAIRED]
past_new = [sc["actual_new"] for _, sc, _ in PAIRED]
past_axis = [1 if sc.get("actual_axis", sc.get("axis_opened")) else 0
             for _, sc, _ in PAIRED]

# N2: protocol seeds updated with the prospective sample's scored
# actuals in arrival order (020, 021, 023, 024, 026).
SAMPLE_PRIOR = ["020", "021", "023", "024", "026"]
s_ni = [ni(sc["actual_new"], sc["actual_revised"], cb_of(pr, sc))
        for pr, sc, pno in PAIRED if pno in SAMPLE_PRIOR]
s_new = [sc["actual_new"] for _, sc, pno in PAIRED if pno in SAMPLE_PRIOR]
s_axis = [a for a, (_, _, pno) in zip(past_axis, PAIRED) if pno in SAMPLE_PRIOR]
assert [pno for _, _, pno in PAIRED if pno in SAMPLE_PRIOR] == SAMPLE_PRIOR
n2_ni = (0.064 + sum(s_ni)) / (1 + len(s_ni))
n2_new = (9.8 + sum(s_new)) / (1 + len(s_new))
n2_axis_p = (4 / 12 + sum(s_axis)) / (1 + len(s_axis))

# N3: no scored same-cluster (AJ) past exists — Paper 027, the only
# prior AJ filing, carries no seal or score (Will-posted stratum).
# Protocol fallback: global mean of past actuals.
same = [k for k, (_, _, pno) in enumerate(PAIRED)
        if CLUSTER.get(pno) == THIS_CLUSTER]
assert same == [], same
cl_ni = sum(past_ni) / len(past_ni)
cl_new = sum(past_new) / len(past_new)
cl_axis_p = sum(past_axis) / len(past_axis)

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
                  "order (020, 021, 023, 024, 026); axis seeded at the "
                  "retrospective rate 4/12 and updated likewise"),
    N3=dict(ni=round(cl_ni, 4), new=round(cl_new, 2),
            ni_abs_error=round(abs(cl_ni - a_ni), 4),
            new_abs_error=round(abs(cl_new - ACT["new"]), 4),
            axis_p=round(cl_axis_p, 4),
            axis_brier=round((cl_axis_p - ACT["axis"]) ** 2, 4),
            src="global-mean fallback: no scored paper has yet been "
                "filed in cluster AJ (its only prior filing, Paper "
                "027, is Will-posted and unscored), so N3 is the mean "
                "of all past actuals in the log (17 paired papers, "
                "008-026), per protocol section 4",
            basis="global mean of past actuals computed from the log"),
)

seed_check = dict(
    sample_prior_ni=[round(x, 4) for x in s_ni],
    sample_prior_counts=s_new,
    n2_ni_after_update=round(n2_ni, 4),
    n2_count_after_update=round(n2_new, 4),
    global_mean_ni=round(cl_ni, 4),
    global_mean_count=round(cl_new, 4),
    past_axis_openings=f"{sum(past_axis)} of {len(past_axis)}",
)

past_errs = []
for pr, sc, _ in PAIRED:
    c = cb_of(pr, sc)
    p_ni = ni(pr["pred_new"], pr["pred_revised"], c)
    past_errs.append(abs(p_ni - ni(sc["actual_new"], sc["actual_revised"], c)))
window = (past_errs + [headline["ni_abs_error"]])[-10:]
rolling10 = round(sum(window) / len(window), 4)

# Running sample tally (scored sample papers after this pass:
# 020, 021, 023, 024, 026, 028). Prior coverage read from the prior
# score scripts' outputs; this paper's from the headline above.
prior_scores = {}
for pno in SAMPLE_PRIOR:
    prior_scores[pno] = json.load(open(f"{HERE}/score_p{pno}_output.json"))
ni_cov = sum(1 for pno in SAMPLE_PRIOR
             if prior_scores[pno]["headline"]["ni_interval_covered"]) \
    + (1 if headline["ni_interval_covered"] else 0)
ct_cov = sum(1 for pno in SAMPLE_PRIOR
             if prior_scores[pno]["headline"]["new_interval_covered"]) \
    + (1 if headline["new_interval_covered"] else 0)
tally = dict(scored_sample_papers=["020", "021", "023", "024", "026", "028"],
             slots_taken=9, sample_size=12,
             ni_interval_coverage=f"{ni_cov} of 6",
             count_interval_coverage=f"{ct_cov} of 6",
             axis_positive_papers_in_sample=0,
             axis_verdict="untested — no axis-positive paper has yet "
                          "arrived in the sample (protocol section 5.4)")

ledger = dict(prior=62, range=[55, 70], after=62,
              note="LEDGER BOOKKEEPING ONLY under the ratified protocol: "
                   "on the revised binning-reliability measure the value "
                   "stands at ~62% (55-70) since 2026-11-14; no gate moved "
                   "on this paper (True exercised only by the house's own "
                   "checks — the author check and the registry's keeping; "
                   "the paper's claims stand attributed; Unknown exercised "
                   "on held ground extended; False unexercised; Fiction "
                   "untouched), so the ledger holds. The Oracle enters no "
                   "score and no criterion.")

out = dict(paper="028", sample="9 of 12", stratum="cron (5 of 5)",
           cluster_filed="AJ extended",
           concepts_before=cb,
           sealed=dict(ni=round(sealed_ni, 4), ni_interval_80=sealed_ni_iv,
                       ni_derivation="NI point and interval computed from "
                                     "the sealed counts by the Index's "
                                     "definition: 9/390; [5/386, 14/395] "
                                     "recorded rounded as [0.013, 0.035]",
                       new=sealed_new, new_interval_80=sealed_new_iv,
                       revised=sealed_rev, axis_prob=sealed_axis_p,
                       links_internal=sealed_lin, links_cross=sealed_lx,
                       questions_opened=before["impact"]["pred_questions_opened"]),
           headline=headline, sensitivity_coarser=sensitivity_coarser,
           sensitivity_finer=sensitivity_finer,
           questions=dict(pred_opened=before["impact"]["pred_questions_opened"],
                          actual_opened=ACT["questions_opened"],
                          actual_closed=ACT["questions_closed"]),
           nulls=nulls, seed_check=seed_check,
           rolling10_abs_ni_error_after_p028=rolling10,
           sample_tally=tally,
           ledger_bookkeeping=ledger)
json.dump(out, open(f"{HERE}/score_p028_output.json", "w"), indent=1)
print(json.dumps(out, indent=1))
