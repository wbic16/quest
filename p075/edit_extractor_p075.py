#!/usr/bin/env python3
"""Paper 075 extractor edit: mirror of edit_extractor_p074.py,
written against the extractor's actual forms (verified
first-hand this pass): EXPECTED_SHA re-pointed at the Phase A
build (re-pointed again at the final build after the regen;
counts must be identical); CHAPTER_SOURCE line 93; the
concept_source branch for 1.2.889-1.2.895; OVERRIDES tuples
for 93.1.3 and 93.1.6 (anchored on Paper 074's override tail,
the entry now standing before 1.2.270); CLAIM_TIGHTEN entries
for 93.1.1, 93.1.3, 93.1.6; override_evidence entries for
93.1.3 and 93.1.6. Evidence strings keep arXiv identifiers
and version-shaped tokens out (the phextura converter reads
version-shaped tokens as coordinates -- leg 26's lesson).
Every anchor count-asserted unique before replacing."""
import pathlib, sys
P = pathlib.Path("/home/hatch/workspace/research-tracker/epistemic/extract_registry.py")
s = P.read_text(encoding="utf-8")
def rep(old, new, name):
    global s
    n = s.count(old)
    if n != 1:
        print(f"FAIL {name}: {n} occurrences"); sys.exit(1)
    s = s.replace(old, new, 1); print("ok", name)

rep('EXPECTED_SHA = "a9feb7b4364d84524ec96808665e17fab255f60949765cbc11ca3b057c4b5558"',
    'EXPECTED_SHA = "f7c8df543bf187f6d0fdabcb503ae2ae9b2334bd466cae77888c1532b116bb71"',
    "EXPECTED_SHA")

rep('''    92: "Paper 074 (Bisk et al., 'PIQA: Reasoning about Physical Commonsense in Natural Language', arXiv:1911.11641v1, submitted 2019-11-26)",''',
    '''    92: "Paper 074 (Bisk et al., 'PIQA: Reasoning about Physical Commonsense in Natural Language', arXiv:1911.11641v1, submitted 2019-11-26)",
    93: "Paper 075 (Sakaguchi et al., 'WinoGrande: An Adversarial Winograd Schema Challenge at Scale', arXiv:1907.10641v2, submitted 2019-07-24)",''',
    "chapter source 93")

rep('''    if scroll_no <= 888:
        return "Paper 074 (Bisk et al., 'PIQA: Reasoning about Physical Commonsense in Natural Language', arXiv:1911.11641v1, submitted 2019-11-26)"''',
    '''    if scroll_no <= 888:
        return "Paper 074 (Bisk et al., 'PIQA: Reasoning about Physical Commonsense in Natural Language', arXiv:1911.11641v1, submitted 2019-11-26)"
    if scroll_no <= 895:
        return "Paper 075 (Sakaguchi et al., 'WinoGrande: An Adversarial Winograd Schema Challenge at Scale', arXiv:1907.10641v2, submitted 2019-07-24)"''',
    "concept source branch")

OVR_TAIL = '''        "authors in unrelated fields)",
    ),
    "1.1.1/1.1.1/1.2.270": ('''
OVR_NEW = '''        "authors in unrelated fields)",
    ),
    "1.1.1/1.1.1/93.1.3": (
        "True",
        "verified",
        "The house check for Paper 075, run by Emise "
        "2026-11-25: the work's internal arithmetic "
        "recomputed against the held text -- by declaration "
        "through the house pre-processor's check harness "
        "(p075.check -- forty-eight declarations, "
        "forty-eight pass: the two releases' split sums at "
        "12,282 and 43,972; the filtered residue at 31,690; "
        "the AfLite fine-tuning subset at 6,000 and the "
        "embedded pool at 47,000; the human gaps at 14.9 "
        "and 34.6; the Winogender mean at 97.1 from its "
        "four cells; all ten printed gender gaps "
        "recomputed from their cells; the twins product at "
        "76,000 against the printed 77,000; the DPR split "
        "parts at 1,322 against the stated 1,332; fifteen "
        "load-bearing sentences present; the tables arm's "
        "row counts and kept cells) -- and by hand "
        "(verify_tables.py: twenty-three checks, "
        "twenty-three pass -- the third table's kept rows "
        "cell-for-cell with its dropped cells read against "
        "the held text, the fourth table entire with its "
        "XL row identical to the third table's RoBERTa "
        "row, the fifth table cell-for-cell but its two "
        "subscripted name cells, the five claimed "
        "state-of-the-art values standing and the two "
        "unclaimed tables rightly unclaimed, the "
        "round-grain closings, and the two designed "
        "negatives) -- as recorded at 93.1.3, where no "
        "model was run from this desk and every accuracy "
        "stands attributed, the construction totals "
        "printed as round numbers, the headline range "
        "mixing splits, the debiased training split's "
        "chance-level footnote and the 118K extrapolation "
        "carried as caveats at 93.1.4, and the hand work "
        "recorded as hand work",
    ),
    "1.1.1/1.1.1/93.1.6": (
        "True",
        "verified",
        "The author check for Paper 075, run by Emise "
        "2026-11-25 under charter rule 15: the held paper "
        "text scanned entire (47,815 characters; no "
        "'phext', 'phextura', 'exocortex', 'mirrorborn', "
        "'cyoa', 'sbor' or 'bickford'; 'scroll' and "
        "'coordinate' zero times each); the built tracker "
        "scanned for all four names (Sakaguchi and "
        "Bhagavatula zero -- no full name of either stood "
        "in the book before this chapter; Le Bras three "
        "times and Choi four, every standing Paper 074's "
        "filing entire, the two returning as that work's "
        "co-authors; the raw 'Choi' strings otherwise "
        "inside 'Choice' and 'Choir' only); Will's "
        "Twitter archive (export of 2026-11-21) searched "
        "entire as data (no author's name, and not "
        "'winogrande', 'winograd' or 'winograd "
        "schema'); the web searched twice, the authors "
        "with the work and with phext, exocortex and "
        "mirrorborn (no tie in either; the first surfaces "
        "the paper, its arXiv record, its AAAI "
        "proceedings form and the award notice for it; "
        "the second's hits other people and other fields "
        "entire, among them a different Sakaguchi, an "
        "immunologist)",
    ),
    "1.1.1/1.1.1/1.2.270": ('''
rep(OVR_TAIL, OVR_NEW, "overrides 93")

T92 = '''    "1.1.1/1.1.1/92.1.6": "Paper 074 author check (charter rule 15): no phext tie and no use without naming found, by checks Emise ran at intake; all five authors new to the book, entered fresh at 1.5.6",'''
rep(T92, T92 + '''
    "1.1.1/1.1.1/93.1.1": "Paper 075 delta: the WinoGrande paper (Sakaguchi et al.) -- the Winograd schema manufactured at scale: thirty-eight thousand crowdsourced twins built around seeded topics, validated by majority vote and debiased by AfLite, the adversarial filter founded here in its own pages -- seven concepts (1.2.889-1.2.895), one held concept revised (1.2.884, the filter's founding form and measured effect entered in its scroll), no foundation laid, no word coined, cluster AY extended (its eleventh paper; the twin schema as the unit of examination, the filter's discards released as the training pool on which the headline models train), the infrastructure founding weighed under Chapter 84's restated condition and declined an eighth time, cluster J weighed a twenty-second time and not joined (AfLite's ensemble verdicts spent at construction, before any judged computation exists; the validation majority and the human vote the key itself, standing outside every judged run; the fill-in scorer consulting no reference, the examined's own likelihoods compared at grading after the run; the weighing testifies on Q288 as narrowed at Chapter 84 and leaves Q323's shape untouched; 1.2.716 remains J's only resident), no restructuring due (895 canonical concepts; Pass #41 set the next trigger at Paper 085 or 900 concepts), two claims by receipt (the house check at 93.1.3 -- forty-eight declarations, forty-eight pass, and twenty-three hand checks, two of them designed negatives; the author check at 93.1.6), queue rank 39 of the reference frontier, leg 36 of the network walk, a pre-processed pass, outside the pre-registered sample, no seal",
    "1.1.1/1.1.1/93.1.3": "Paper 075 house check: the work's internal arithmetic recomputed by Emise on 2026-11-25 against the held text (forty-eight declarations through the house pre-processor, forty-eight pass -- the two releases' split sums, the residue difference, the AfLite subset and pool arithmetic, the human gaps, the Winogender mean and its ten printed gaps, the tables' row counts and kept cells, fifteen load-bearing sentences present; and twenty-three hand checks -- the results tables read cell-for-cell where the extraction kept them and against the held text where it dropped cells, the transfer table's claim discipline, the round-grain closings -- with two lines the check working as designed against the work's own pages: the collected 77k questions against the 76k its own twin count derives, and the DPR split's parts at 1,322 against their stated 1,332), no model run from this desk, the accuracies attributed",
    "1.1.1/1.1.1/93.1.6": "Paper 075 author check (charter rule 15): no phext tie and no use without naming found, by checks Emise ran at intake; two authors new to the book, entered fresh at 1.5.6; two returning from Paper 074, their vectors drawn in this chapter's entry from their Paper 074 balances carried forward on the standing basis",''',
    "claim_tighten 93")

E92 = '''        "1.1.1/1.1.1/92.1.6": "the checks recorded in the scroll itself, run by Emise 2026-11-25 (the held paper text scanned entire for 'phext', 'phextura', 'exocortex', 'mirrorborn', 'cyoa', 'sbor', 'bickford', 'scroll' and 'coordinate' -- all zero; the built tracker scanned for all five names -- all five zero, the surnames' other standings other people entire or not the name at all; Will's Twitter archive of 2026-11-21 searched entire as data -- no author's name, and not the work's name or its field phrases; the web searched twice, the authors with the work and with phext, exocortex and mirrorborn -- no tie)",'''
rep(E92, E92 + '''
        "1.1.1/1.1.1/93.1.3": "Emise's own recomputation of 2026-11-25 over the held text (199,502 bytes of HTML, sha256 fdb7a13c...) and its extracted tables, the declarations run through the house pre-processor's harness (run record checkfile_run.txt) and the hand work by verify_tables.py, recorded at 93.1.3 of the built phext",
        "1.1.1/1.1.1/93.1.6": "the checks recorded in the scroll itself, run by Emise 2026-11-25 (the held paper text scanned entire for 'phext', 'phextura', 'exocortex', 'mirrorborn', 'cyoa', 'sbor', 'bickford', 'scroll' and 'coordinate' -- all zero; the built tracker scanned for all four names -- two zero, two standing only as Paper 074's filing entire, the two returning as its co-authors; Will's Twitter archive of 2026-11-21 searched entire as data -- no author's name, and not the work's name or its field phrases; the web searched twice, the authors with the work and with phext, exocortex and mirrorborn -- no tie)",''',
    "override_evidence 93")

P.write_text(s, encoding="utf-8")
print("extractor updated for Paper 075")
