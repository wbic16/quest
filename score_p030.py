"""Protocol scorer — Paper 030 (protocol sample slot 10 of 12, stratum far 1 of 3).

Scores the sealed BEFORE record for Paper 030 (arXiv:2611.22703, Chen
& Li, "The Minimal Background Period for Infinitely Many Spectral
Gaps in Anderson-Bernoulli Models") against the filed actuals, under
evaluation-preregistration.md (ratified 2026-11-14) sections 2-4.
All arithmetic is done here; no score anywhere is hand-computed.

The far pick: chosen mechanically from the window's scan records
(protocol section 1) — fewest held clusters touched (0), first in
scan order across the window scans (the 2026-11-18 scan's declared
mechanical far candidate; scans 2026-11-14/16/17 bottomed at 1
touch; 2026-11-19 and 2026-11-20 preserved later 0-touch
candidates). Seal committed blind before any full-text access
(quest commit 099051c).

Sealed-NI derivation: the seal carries the count point and interval
(pred_new 8, pred_new_interval_80 [5, 12], pred_revised 0), the NI
point 0.0194 and the NI interval [0.012, 0.029] recorded at the
seal; by the Index's definition NI = (new + 0.5*revised) /
(concepts_before + new): point 8/412 = 0.0194; interval image
[5/409, 12/416] = [0.0122, 0.0288], recorded rounded as
[0.012, 0.029]. The rounded sealed interval is what coverage is
judged against.

Filed actuals (headline filing, Chapter 47 of research.phext):
  14 new concepts (1.2.405-1.2.418, cluster AL founded), 0 revised,
  axis actual 0 (judged in writing at filing, at 47.1.5, before
  this script ran), links 16 internal / 0 cross, questions
  opened 4, closed 0.
Sensitivity filing (the permitted alternative, recorded at
  47.1.5): the coarser grain (transversality by the Wronskian,
  1.2.411, folded into the connection 1.2.410, and the common
  spectrum, 1.2.415, folded into spectral exclusion 1.2.416):
  12 new concepts, NI 12/416 = 0.0288. Links were not recomputed
  for the alternative in the delta record, so no link errors are
  scored for the sensitivity line — stated here, not filled in.

Nulls (protocol section 4), scored on this same paper by this
same script:
  N1: flat NI 0.05, axis probability 0.05; concept count implied.
  N2: expanding mean seeded with the protocol's declared seeds
      (NI 0.064, count 9.8), updated with the prospective sample's
      scored actuals in arrival order (020, 021, 023, 024, 026,
      028); axis likewise seeded at 4/12.
  N3: same-cluster past mean, global-mean fallback. This paper
      founds cluster AL; no scored same-cluster past exists, so
      N3 falls back to the global mean of all past actuals in
      the log (Papers 008-028 paired records).
The Oracle enters NO score (protocol section 2). The ledger
statement is recorded at the end, labelled bookkeeping.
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

before = next(r for r in recs if str(r.get("paper")) == "030"
              and r.get("phase") == "BEFORE")
pred_list = [r for r in recs if "pred_new" in r and "actual_new" not in r
             and str(r.get("paper")) != "030"]
scores = [r for r in recs if "actual_new" in r]
assert len(scores) == 18 and len(pred_list) == 18, (len(scores), len(pred_list))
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
           "024": "O", "026": "O", "028": "AJ"}
THIS_CLUSTER = "AL"

def ni(new, revised, cb):
    return (new + 0.5 * revised) / (cb + new)

cb = before["concepts_before"]                       # 404
sealed_new = before["pred_new"]                       # 8
sealed_new_iv = before["pred_new_interval_80"]        # [5, 12]
sealed_rev = before["pred_revised"]                   # 0
sealed_ni = ni(sealed_new, sealed_rev, cb)            # 0.0194 by definition
sealed_ni_iv = before["ni_interval"]                  # [0.012, 0.029], as sealed
sealed_axis_p = before["pred_axis_prob"]              # 0.15
sealed_lin = before["pred_links_internal"]            # 10
sealed_lx = before["pred_links_cross_cluster"]       # 1

ACT = dict(new=14, revised=0, axis=0, links_in=16, links_cross=0,
           questions_opened=4, questions_closed=0)
ALT_COARSE = dict(new=12, revised=0, axis=0)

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
sensitivity_finer = None

a_ni = ni(ACT["new"], ACT["revised"], cb)

def cb_of(pr, sc):
    return sc.get("concepts_before_sealed", pr.get("concepts_before"))

past_ni = [ni(sc["actual_new"], sc["actual_revised"], cb_of(pr, sc))
           for pr, sc, _ in PAIRED]
past_new = [sc["actual_new"] for _, sc, _ in PAIRED]
past_axis = [1 if sc.get("actual_axis", sc.get("axis_opened")) else 0
             for _, sc, _ in PAIRED]

# N2: protocol seeds updated with the prospective sample's scored
# actuals in arrival order (020, 021, 023, 024, 026, 028).
SAMPLE_PRIOR = ["020", "021", "023", "024", "026", "028"]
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
                  "order (020, 021, 023, 024, 026, 028); axis seeded at the "
                  "retrospective rate 4/12 and updated likewise"),
    N3=dict(ni=round(cl_ni, 4), new=round(cl_new, 2),
            ni_abs_error=round(abs(cl_ni - a_ni), 4),
            new_abs_error=round(abs(cl_new - ACT["new"]), 4),
            axis_p=round(cl_axis_p, 4),
            axis_brier=round((cl_axis_p - ACT["axis"]) ** 2, 4),
            src="global-mean fallback: this paper founds cluster AL, "
                "so no scored same-cluster past exists; N3 is the "
                "mean of all past actuals in the log (18 paired "
                "papers, 008-028), per protocol section 4",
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
# 020, 021, 023, 024, 026, 028, 030). Prior coverage read from the prior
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
tally = dict(scored_sample_papers=["020", "021", "023", "024", "026", "028", "030"],
             slots_taken=10, sample_size=12,
             ni_interval_coverage=f"{ni_cov} of 7",
             count_interval_coverage=f"{ct_cov} of 7",
             axis_positive_papers_in_sample=0,
             axis_verdict="untested — no axis-positive paper has yet "
                          "arrived in the sample (protocol section 5.4)")

ledger = dict(prior=62, range=[55, 70], after=62,
              note="LEDGER BOOKKEEPING ONLY under the ratified protocol: "
                   "on the revised binning-reliability measure the value "
                   "stands at ~62% (55-70) since 2026-11-14; no gate moved "
                   "on this paper (True exercised by the house's own "
                   "recomputation of the paper's Appendix A exact rational "
                   "evaluations, which matched to the digit — the gate "
                   "already stands met; the paper's remaining claims stand "
                   "attributed; Unknown exercised on wholly new ground; "
                   "False unexercised; Fiction untouched), so the ledger "
                   "holds. The Oracle enters no score and no criterion.")

out = dict(paper="030", sample="10 of 12", stratum="far (1 of 3)",
           cluster_filed="AL founded",
           concepts_before=cb,
           sealed=dict(ni=round(sealed_ni, 4), ni_interval_80=sealed_ni_iv,
                       ni_derivation="NI point and interval computed from "
                                     "the sealed counts by the Index's "
                                     "definition: 8/412; [5/409, 12/416] "
                                     "recorded rounded as [0.012, 0.029]",
                       new=sealed_new, new_interval_80=sealed_new_iv,
                       revised=sealed_rev, axis_prob=sealed_axis_p,
                       links_internal=sealed_lin, links_cross=sealed_lx,
                       questions_opened=before["pred_questions_opened"]),
           headline=headline, sensitivity_coarser=sensitivity_coarser,
           sensitivity_finer=sensitivity_finer,
           questions=dict(pred_opened=before["pred_questions_opened"],
                          actual_opened=ACT["questions_opened"],
                          actual_closed=ACT["questions_closed"]),
           nulls=nulls, seed_check=seed_check,
           rolling10_abs_ni_error_after_p030=rolling10,
           sample_tally=tally,
           ledger_bookkeeping=ledger)
json.dump(out, open(f"{HERE}/score_p030_output.json", "w"), indent=1)
print(json.dumps(out, indent=1))
