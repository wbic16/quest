#!/usr/bin/env python3
"""Paper 073 extractor edit: mirror of edit_extractor_p072.py,
written against the extractor's actual forms (verified
first-hand this pass): EXPECTED_SHA re-pointed at the Phase A
build (re-pointed again at the final build after the regen;
counts must be identical); CHAPTER_SOURCE line 91; the
concept_source branch for 1.2.875-1.2.881; OVERRIDES tuples
for 91.1.3 and 91.1.6 (anchored on Paper 072's override tail,
the entry now standing before 1.2.270); CLAIM_TIGHTEN entries
for 91.1.1, 91.1.3, 91.1.6; override_evidence entries for
91.1.3 and 91.1.6. Evidence strings keep arXiv identifiers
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

rep('EXPECTED_SHA = "dc950c44218d781db9310ef7ea9a77e9c5b886b803f791a666437229a9a9c879"',
    'EXPECTED_SHA = "ec4b1f23ad6eb14b991ad8e3cc428c43f3fdb0f82e0bc8b8424d329140e254ce"',
    "EXPECTED_SHA")

rep('''    90: "Paper 072 (Cobbe et al., 'Training Verifiers to Solve Math Word Problems', arXiv:2110.14168v2, submitted 2021-10-27)",''',
    '''    90: "Paper 072 (Cobbe et al., 'Training Verifiers to Solve Math Word Problems', arXiv:2110.14168v2, submitted 2021-10-27)",
    91: "Paper 073 (Hendrycks et al., 'Measuring Massive Multitask Language Understanding', arXiv:2009.03300v3, submitted 2020-09-07)",''',
    "chapter source 91")

rep('''    if scroll_no <= 874:
        return "Paper 072 (Cobbe et al., 'Training Verifiers to Solve Math Word Problems', arXiv:2110.14168v2, submitted 2021-10-27)"''',
    '''    if scroll_no <= 874:
        return "Paper 072 (Cobbe et al., 'Training Verifiers to Solve Math Word Problems', arXiv:2110.14168v2, submitted 2021-10-27)"
    if scroll_no <= 881:
        return "Paper 073 (Hendrycks et al., 'Measuring Massive Multitask Language Understanding', arXiv:2009.03300v3, submitted 2020-09-07)"''',
    "concept source branch")

OVR_TAIL = '''        "one surname hit a different Bickford entire)",
    ),
    "1.1.1/1.1.1/1.2.270": ('''
OVR_NEW = '''        "one surname hit a different Bickford entire)",
    ),
    "1.1.1/1.1.1/91.1.3": (
        "True",
        "verified",
        "The house check for Paper 073, run by Emise 2026-11-25: "
        "the work's internal arithmetic recomputed against the "
        "held text -- by declaration through the house "
        "pre-processor's check harness (p073.check -- twenty-"
        "eight declarations, twenty-seven pass and one at "
        "tension: the first table kept entire with its cells, "
        "its printed averages weighted by per-subject counts "
        "the work does not print, five rows beyond rounding "
        "grain of the unweighted mean and all within half a "
        "point; the split sum at 15,904 against the printed "
        "total of 15,908; the development set at five times "
        "fifty-seven; development and validation together at "
        "1,825; the abstract margin at 18.9 points; the test "
        "mean at exactly 247 to a subject; nineteen "
        "load-bearing sentences present) -- and by hand "
        "(verify_tables.py: twenty-four checks, twenty-four "
        "pass -- the first table against the appendix "
        "restatements cell-for-cell for the three models both "
        "print; the second table's fifty-seven tasks and its "
        "supercategories summing to fifty-seven; the "
        "appendix's worked-example figures running 14 to 70, "
        "one to a task; the thirty-two references counted; "
        "the minimum-size consistency; and the designed "
        "negative -- the printed total exceeding the sum of "
        "its printed splits by exactly four) -- as recorded "
        "at 91.1.3, where no model was run from this desk and "
        "every accuracy stands attributed, the per-task "
        "accuracies figure-borne entire but for the extremes "
        "the text names, the expert line a construction, the "
        "sizes the work's own labels and the calibration "
        "headline a maximum, carried as caveats at 91.1.4, "
        "and the hand work recorded as hand work",
    ),
    "1.1.1/1.1.1/91.1.6": (
        "True",
        "verified",
        "The author check for Paper 073, run by Emise "
        "2026-11-25 under charter rule 15: the held paper "
        "text scanned entire (77,887 characters; no 'phext', "
        "'Phext', 'scrollspace', 'Mirrorborn', 'Exocortex', "
        "'wbic16' or 'Bickford'; 'scroll' and 'coordinate' "
        "zero times each); the built tracker scanned for all "
        "seven names (six zero; one occurring four times, "
        "only as a co-author of Paper 065, checked in full "
        "there -- one author returning, his vector drawn in "
        "this chapter's researchers entry from his Paper 065 "
        "balance on the standing basis, this filing's "
        "increments carried whole; 'Hendrycks' five times, "
        "bibliography and queue mentions of his other works; "
        "'Song' seven times, other people entire); Will's "
        "Twitter archive (export of 2026-11-21) searched "
        "entire as data (no author's name at all, and not "
        "the work's title); the web searched twice, the "
        "authors with the work and with phext, Bickford and "
        "Exocortex (no tie in either; the first surfaces the "
        "paper, its arXiv record, its ICLR 2021 notices and "
        "independent summaries; the second's hits Will's own "
        "phext publicity, in which no author appears)",
    ),
    "1.1.1/1.1.1/1.2.270": ('''
rep(OVR_TAIL, OVR_NEW, "overrides 91")

T90 = '''    "1.1.1/1.1.1/90.1.6": "Paper 072 author check (charter rule 15): no phext tie and no use without naming found, by checks Emise ran at intake; five of the twelve authors new to the book, entered fresh at 1.5.6; seven returning from Paper 070, their vectors drawn in this chapter's entry from their Paper 070 balances carried forward on the standing basis",'''
rep(T90, T90 + '''
    "1.1.1/1.1.1/91.1.1": "Paper 073 delta: the MMLU paper (Hendrycks et al.) -- a fixed table of fifty-seven subjects across the whole curriculum, 14,079 test questions, administered zero-shot and few-shot as a pretraining examination that is never trained on -- seven concepts (1.2.875-1.2.881), no foundation laid, no held concept revised, no word coined, cluster AY extended (its ninth paper; the examination country's broadest table, the union of its single-domain residents' domains), the infrastructure founding weighed under Chapter 84's restated condition and declined a sixth time, cluster J weighed a twentieth time and not joined (the key consulted at grading after the run; the five worked examples spent as steering before it; the calibration reading performed on the work afterward and spent in no computation; the contamination audit's verdict spent on the table's own standing; the weighing testifies on Q288 as narrowed at Chapter 84 and leaves Q323's shape untouched; 1.2.716 remains J's only resident), a restructuring falls due (881 canonical concepts, across the 880 line set by Pass #40) and stands for its own pass, two claims by receipt (the house check at 91.1.3 -- twenty-eight declarations, twenty-seven pass and one at tension, and twenty-four hand checks; the author check at 91.1.6), queue rank 37 of the reference frontier, leg 34 of the network walk, a pre-processed pass, outside the pre-registered sample, no seal",
    "1.1.1/1.1.1/91.1.3": "Paper 073 house check: the work's internal arithmetic recomputed by Emise on 2026-11-25 against the held text (twenty-eight declarations through the house pre-processor, twenty-seven pass and one at tension -- the first table kept entire, its weighted averages beyond exact recomputation from the printed cells, five rows beyond rounding grain and all within half a point; and twenty-four hand checks -- the splits closing, the first table against the appendix cell-for-cell, the second table's tasks and supercategories summing to fifty-seven, the appendix's example figures one to a task, the bibliography counted -- with one line the check working as designed against the work's own pages: the printed total of 15,908 against the split sum of 15,904, four questions unaccounted), no model run from this desk, the accuracies attributed",
    "1.1.1/1.1.1/91.1.6": "Paper 073 author check (charter rule 15): no phext tie and no use without naming found, by checks Emise ran at intake; six of the seven authors new to the book, entered fresh at 1.5.6; one returning from Paper 065, his vector drawn in this chapter's entry from his Paper 065 balance carried forward on the standing basis",''',
    "claim_tighten 91")

E90 = '''        "1.1.1/1.1.1/90.1.6": "the checks recorded in the scroll itself, run by Emise 2026-11-25 (the held paper text scanned entire for 'phext', 'Phext', 'scrollspace', 'Mirrorborn', 'Exocortex', 'wbic16', 'Bickford', 'scroll' and 'coordinate' -- all zero; the built tracker scanned for all twelve names -- five zero, seven only as Paper 070 standings, 'Kaiser' once more as another work's byline surname; Will's Twitter archive of 2026-11-21 searched entire as data -- one author as a mention record, one twice in a single quoted tweet about a company's funding, neither tied to phext; the web searched twice, the authors with the work and with phext, Bickford and Exocortex -- no tie)",'''
rep(E90, E90 + '''
        "1.1.1/1.1.1/91.1.3": "Emise's own recomputation of 2026-11-25 over the held text (228,585 bytes of HTML, sha256 6d3c8591...) and its extracted tables, the declarations run through the house pre-processor's harness (run record checkfile_run.txt) and the hand work by verify_tables.py, recorded at 91.1.3 of the built phext",
        "1.1.1/1.1.1/91.1.6": "the checks recorded in the scroll itself, run by Emise 2026-11-25 (the held paper text scanned entire for 'phext', 'Phext', 'scrollspace', 'Mirrorborn', 'Exocortex', 'wbic16', 'Bickford', 'scroll' and 'coordinate' -- all zero; the built tracker scanned for all seven names -- six zero, one four times as Paper 065 standings only, the surnames' other hits other people and other works entire; Will's Twitter archive of 2026-11-21 searched entire as data -- no author's name at all, and not the work's title; the web searched twice, the authors with the work and with phext, Bickford and Exocortex -- no tie)",''',
    "override_evidence 91")

P.write_text(s, encoding="utf-8")
print("extractor updated for Paper 073")
