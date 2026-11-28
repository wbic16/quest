#!/usr/bin/env python3
"""Paper 074 extractor edit: mirror of edit_extractor_p073.py,
written against the extractor's actual forms (verified
first-hand this pass): EXPECTED_SHA re-pointed at the Phase A
build (re-pointed again at the final build after the regen;
counts must be identical); CHAPTER_SOURCE line 92; the
concept_source branch for 1.2.882-1.2.888; OVERRIDES tuples
for 92.1.3 and 92.1.6 (anchored on Paper 073's override tail,
the entry now standing before 1.2.270); CLAIM_TIGHTEN entries
for 92.1.1, 92.1.3, 92.1.6; override_evidence entries for
92.1.3 and 92.1.6. Evidence strings keep arXiv identifiers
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

rep('EXPECTED_SHA = "e5f418c32e76f44dd8c174984edf333abd65ef325bc3c2ba1d30997e40e2ec58"',
    'EXPECTED_SHA = "727c6836b70ae263bd51cac6b236138925f0c0723ec34197d0ba189db93f7451"',
    "EXPECTED_SHA")

rep('''    91: "Paper 073 (Hendrycks et al., 'Measuring Massive Multitask Language Understanding', arXiv:2009.03300v3, submitted 2020-09-07)",''',
    '''    91: "Paper 073 (Hendrycks et al., 'Measuring Massive Multitask Language Understanding', arXiv:2009.03300v3, submitted 2020-09-07)",
    92: "Paper 074 (Bisk et al., 'PIQA: Reasoning about Physical Commonsense in Natural Language', arXiv:1911.11641v1, submitted 2019-11-26)",''',
    "chapter source 92")

rep('''    if scroll_no <= 881:
        return "Paper 073 (Hendrycks et al., 'Measuring Massive Multitask Language Understanding', arXiv:2009.03300v3, submitted 2020-09-07)"''',
    '''    if scroll_no <= 881:
        return "Paper 073 (Hendrycks et al., 'Measuring Massive Multitask Language Understanding', arXiv:2009.03300v3, submitted 2020-09-07)"
    if scroll_no <= 888:
        return "Paper 074 (Bisk et al., 'PIQA: Reasoning about Physical Commonsense in Natural Language', arXiv:1911.11641v1, submitted 2019-11-26)"''',
    "concept source branch")

OVR_TAIL = '''        "phext publicity, in which no author appears)",
    ),
    "1.1.1/1.1.1/1.2.270": ('''
OVR_NEW = '''        "phext publicity, in which no author appears)",
    ),
    "1.1.1/1.1.1/92.1.3": (
        "True",
        "verified",
        "The house check for Paper 074, run by Emise "
        "2026-11-25: the work's internal arithmetic "
        "recomputed against the held text -- by declaration "
        "through the house pre-processor's check harness "
        "(p074.check -- twenty-three declarations, "
        "twenty-three pass: the first table kept with its "
        "scores by the tables arm, its model-name column "
        "dropped by the extraction and read against the "
        "held text; the test gain at 7.9 points; the "
        "cross-split gap at 17.8 and the same-split gap at "
        "15.7; the caption's overshoot at 2.2; the "
        "per-pair word total at 50.4 and the derivable "
        "training total at 806,400 against the claimed 3.7 "
        "million, an excess of 2,893,600; the parameter "
        "ratio at 2.8629 on the printed sizes; the "
        "vocabulary uniques summing to 12,241; the "
        "majority margins at 0.5 and 0.4; seven "
        "load-bearing sentences present) -- and by hand "
        "(verify_tables.py: twenty-four checks, twenty-four "
        "pass -- the first table's eight rows cell-for-cell "
        "including the human row's empty test cell; BERT "
        "worst of the three models on both splits; the "
        "abstract's rounded figures against the printed "
        "94.9 and 77.1; the pivot accuracies printed, water "
        "75, spoon 90, freeze 66; the human score a majority "
        "vote on development data; the splits printed as "
        "round numbers only; the six seeding categories; "
        "the two qualification thresholds; and the three "
        "designed negatives) -- as recorded at 92.1.3, "
        "where no model was run from this desk and every "
        "accuracy stands attributed, the human score "
        "measured on validation only, the splits printed "
        "as round numbers only, the reported scores "
        "best-of-search and the key carrying unmeasured "
        "noise of its own, carried as caveats at 92.1.4, "
        "and the hand work recorded as hand work",
    ),
    "1.1.1/1.1.1/92.1.6": (
        "True",
        "verified",
        "The author check for Paper 074, run by Emise "
        "2026-11-25 under charter rule 15: the held paper "
        "text scanned entire (41,051 characters; no "
        "'phext', 'phextura', 'exocortex', 'mirrorborn', "
        "'cyoa', 'sbor' or 'bickford'; 'scroll' and "
        "'coordinate' zero times each); the built tracker "
        "scanned for all five names (all five zero -- no "
        "full name of any author stood in the book before "
        "this chapter; 'Bisk', 'Zellers' and 'Choi' zero at "
        "word boundary, the raw 'Choi' strings inside "
        "'Choice' and 'Choir' only; 'Gao' thirty-eight "
        "times, other people entire -- Leo Gao of Paper "
        "065 and the evaluation-harness bylines); Will's "
        "Twitter archive (export of 2026-11-21) searched "
        "entire as data (no author's name, and not 'piqa', "
        "'physical commonsense' or 'physical "
        "interaction'); the web searched twice, the "
        "authors with the work and with phext, exocortex "
        "and mirrorborn (no tie in either; the first "
        "surfaces the paper, its arXiv record, its AAAI "
        "proceedings entry and the authors' own pages; "
        "the second's hits other works citing these "
        "authors in unrelated fields)",
    ),
    "1.1.1/1.1.1/1.2.270": ('''
rep(OVR_TAIL, OVR_NEW, "overrides 92")

T91 = '''    "1.1.1/1.1.1/91.1.6": "Paper 073 author check (charter rule 15): no phext tie and no use without naming found, by checks Emise ran at intake; six of the seven authors new to the book, entered fresh at 1.5.6; one returning from Paper 065, his vector drawn in this chapter's entry from his Paper 065 balance carried forward on the standing basis",'''
rep(T91, T91 + '''
    "1.1.1/1.1.1/92.1.1": "Paper 074 delta: the PIQA paper (Bisk et al.) -- a paired examination of physical commonsense: a goal in plain words and two finished solutions of which exactly one is correct, built against reporting bias, the silence of text about the obvious -- seven concepts (1.2.882-1.2.888), no foundation laid, no held concept revised, no word coined, cluster AY extended (its tenth paper; the examination country's smallest table, the pair itself the unit of examination), the infrastructure founding weighed under Chapter 84's restated condition and declined a seventh time, cluster J weighed a twenty-first time and not joined (the pair-scoring softmax the examined's own two scores, computed independently against the goal and spent at grading after the run; the adversarial filter's verdicts spent at construction, before any judged computation exists; the human majority vote the key itself, standing outside every judged run; the weighing testifies on Q288 as narrowed at Chapter 84 and leaves Q323's shape untouched; 1.2.716 remains J's only resident), no restructuring due (888 canonical concepts; Pass #41 set the next trigger at Paper 085 or 900 concepts), two claims by receipt (the house check at 92.1.3 -- twenty-three declarations, twenty-three pass, and twenty-four hand checks, three of them designed negatives; the author check at 92.1.6), queue rank 38 of the reference frontier, leg 35 of the network walk, a pre-processed pass, outside the pre-registered sample, no seal",
    "1.1.1/1.1.1/92.1.3": "Paper 074 house check: the work's internal arithmetic recomputed by Emise on 2026-11-25 against the held text (twenty-three declarations through the house pre-processor, twenty-three pass -- the first table kept with its scores, the gain and gap arithmetic, the derivable token total against the claimed figure, the parameter ratio, the vocabulary sum, the majority margins, seven load-bearing sentences present; and twenty-four hand checks -- the table's eight rows cell-for-cell, the human row's empty test cell, BERT worst of three on both splits, the abstract's rounded figures, the pivot accuracies as printed, the splits as round numbers only -- with three lines the check working as designed against the work's own pages: the caption's gap of roughly twenty against the largest printable 17.8, the token claim at 4.59 times the derivable total, and 'twice the number of parameters' at 2.86 on the printed sizes), no model run from this desk, the accuracies attributed",
    "1.1.1/1.1.1/92.1.6": "Paper 074 author check (charter rule 15): no phext tie and no use without naming found, by checks Emise ran at intake; all five authors new to the book, entered fresh at 1.5.6",''',
    "claim_tighten 92")

E91 = '''        "1.1.1/1.1.1/91.1.6": "the checks recorded in the scroll itself, run by Emise 2026-11-25 (the held paper text scanned entire for 'phext', 'Phext', 'scrollspace', 'Mirrorborn', 'Exocortex', 'wbic16', 'Bickford', 'scroll' and 'coordinate' -- all zero; the built tracker scanned for all seven names -- six zero, one four times as Paper 065 standings only, the surnames' other hits other people and other works entire; Will's Twitter archive of 2026-11-21 searched entire as data -- no author's name at all, and not the work's title; the web searched twice, the authors with the work and with phext, Bickford and Exocortex -- no tie)",'''
rep(E91, E91 + '''
        "1.1.1/1.1.1/92.1.3": "Emise's own recomputation of 2026-11-25 over the held text (128,765 bytes of HTML, sha256 dbd40409...) and its extracted tables, the declarations run through the house pre-processor's harness (run record checkfile_run.txt) and the hand work by verify_tables.py, recorded at 92.1.3 of the built phext",
        "1.1.1/1.1.1/92.1.6": "the checks recorded in the scroll itself, run by Emise 2026-11-25 (the held paper text scanned entire for 'phext', 'phextura', 'exocortex', 'mirrorborn', 'cyoa', 'sbor', 'bickford', 'scroll' and 'coordinate' -- all zero; the built tracker scanned for all five names -- all five zero, the surnames' other standings other people entire or not the name at all; Will's Twitter archive of 2026-11-21 searched entire as data -- no author's name, and not the work's name or its field phrases; the web searched twice, the authors with the work and with phext, exocortex and mirrorborn -- no tie)",''',
    "override_evidence 92")

P.write_text(s, encoding="utf-8")
print("extractor updated for Paper 074")
