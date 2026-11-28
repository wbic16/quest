#!/usr/bin/env python3
"""Paper 070 extractor edit: mirror of edit_extractor_p069.py,
written against the extractor's actual forms (verified
first-hand this pass): EXPECTED_SHA re-pointed at the Phase A
build (re-pointed again at the final build after the Section
4 regen; counts must be identical); CHAPTER_SOURCE line 88;
the concept_source branch for 1.2.854-1.2.860; OVERRIDES
tuples for 88.1.3 and 88.1.6; CLAIM_TIGHTEN entries for
88.1.1, 88.1.3, 88.1.6; override_evidence entries for 88.1.3
and 88.1.6. Evidence strings keep arXiv identifiers and
version-shaped tokens out (the phextura converter reads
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

rep('EXPECTED_SHA = "3c0656dc16c78a43cd73b6ed12278c709a0b6f4c540999f9c6c77a4f9ad5a5ce"',
    'EXPECTED_SHA = "6305020cf51baf20496e06f8cdf16f206912eccbac871832f69da0fa8e6a96e0"',
    "EXPECTED_SHA")

rep('''    87: "Paper 069 (Ting Chen, Ruixiang Zhang & Geoffrey Hinton, 'Analog Bits: Generating Discrete Data using Diffusion Models with Self-Conditioning', arXiv:2208.04202v2, submitted 2022-08-08)",''',
    '''    87: "Paper 069 (Ting Chen, Ruixiang Zhang & Geoffrey Hinton, 'Analog Bits: Generating Discrete Data using Diffusion Models with Self-Conditioning', arXiv:2208.04202v2, submitted 2022-08-08)",
    88: "Paper 070 (Chen et al., 'Evaluating Large Language Models Trained on Code', arXiv:2107.03374v2, submitted 2021-07-07)",''',
    "chapter source 88")

rep('''    if scroll_no <= 853:
        return "Paper 069 (Ting Chen, Ruixiang Zhang & Geoffrey Hinton, 'Analog Bits: Generating Discrete Data using Diffusion Models with Self-Conditioning', arXiv:2208.04202v2, submitted 2022-08-08)"''',
    '''    if scroll_no <= 853:
        return "Paper 069 (Ting Chen, Ruixiang Zhang & Geoffrey Hinton, 'Analog Bits: Generating Discrete Data using Diffusion Models with Self-Conditioning', arXiv:2208.04202v2, submitted 2022-08-08)"
    if scroll_no <= 860:
        return "Paper 070 (Chen et al., 'Evaluating Large Language Models Trained on Code', arXiv:2107.03374v2, submitted 2021-07-07)"''',
    "concept source branch")

OVR_TAIL = '''        "record and its teaching afterlife)",
    ),
    "1.1.1/1.1.1/1.2.270": ('''
OVR_NEW = '''        "record and its teaching afterlife)",
    ),
    "1.1.1/1.1.1/88.1.3": (
        "True",
        "verified",
        "The house check for Paper 070, run by Emise 2026-11-25: "
        "the work's internal arithmetic recomputed against the "
        "held text and its extracted tables -- by declaration "
        "through the house pre-processor's check harness "
        "(p070.check -- five declarations, five pass: the five "
        "tables' row counts in the extraction, one, fifteen, "
        "nine, three and five, the arm's cells emptied on this "
        "dialect) -- and by hand (verify_tables.py: Table 1 "
        "monotone in the budget on all thirteen rows and the "
        "Codex ladder strictly increasing with size at every "
        "budget; the prose's roundings exact where they are "
        "roundings -- 28.81 as 28.8, 13.17 as 13.2, 2.58 and "
        "7.59 as 2.6 and 7.6; Table 2's raw rows monotone on "
        "all three tiers and its filtered pass@1 above its raw "
        "pass@100 on the introductory tier; all eighteen "
        "timeout-inclusive brackets at or above their plain "
        "cells; Figure 1's caption and Section 1 in exact "
        "agreement at 37.7, 44.5 and 77.5; the estimator of "
        "equation (1) unbiased in simulation at n of 200 "
        "across four regimes while the naive plug-in "
        "underestimates in every regime, by 0.0905 at p of "
        "0.01 and k of 100; 164 problems at an average of 7.7 "
        "tests implying 1,262.8; the training filter's cut of "
        "179 to 159 gigabytes an 11.2 percent reduction) "
        "-- as recorded at 88.1.3, where no model was run "
        "from this desk and every generation score stands "
        "attributed, the abstract's GPT-J figure and sampling "
        "headline, Section 3.4's coarse equivalences and "
        "truncated figure, and the examination's two sizes "
        "carried as caveats at 88.1.4, and the hand work "
        "recorded as hand work",
    ),
    "1.1.1/1.1.1/88.1.6": (
        "True",
        "verified",
        "The author check for Paper 070, run by Emise "
        "2026-11-25 under charter rule 15: the held paper "
        "text scanned entire (162,686 characters; no 'phext', "
        "'phextura', 'Exocortex', 'Mirrorborn', 'CYOA', "
        "'SBOR' or 'Bickford'; 'scroll' and 'coordinate' zero "
        "times each); the built tracker scanned for all "
        "fifty-eight names (every one zero -- all fifty-eight "
        "authors new to the book, the largest byline it has "
        "taken in); Will's Twitter archive (export of "
        "2026-11-21) searched entire as data (eight of the "
        "names occur -- Jerry Tworek once, Greg Brockman "
        "eleven times, Alex Paino twice, Miles Brundage five "
        "times, Mira Murati four, Dario Amodei six, Ilya "
        "Sutskever twice, Wojciech Zaremba once -- every "
        "sampled context a user-mention record or quoted "
        "public discourse about public figures, none a tie "
        "to Will or his work; the work's own words in their "
        "public senses across the archive's years; the "
        "remaining fifty names zero); the web searched "
        "twice, the authors with the work and with phext, "
        "Bickford and Exocortex (no tie in either; the first "
        "surfaces the paper, its arXiv record and its long "
        "afterlife)",
    ),
    "1.1.1/1.1.1/1.2.270": ('''
rep(OVR_TAIL, OVR_NEW, "overrides 88")

T69 = '''    "1.1.1/1.1.1/87.1.6": "Paper 069 author check (charter rule 15): no phext tie and no use without naming found, by checks Emise ran at intake; Chen and Hinton new to the book, entered fresh at 1.5.6; Zhang returning from Paper 038, his vector updated not redrawn",'''
rep(T69, T69 + '''
    "1.1.1/1.1.1/88.1.1": "Paper 070 delta: the Codex evaluation (Chen et al.) -- an examination of 164 hand-written programming problems graded by executing candidates against unit tests inside a sandbox, counted by pass@k with its unbiased estimator; the oracle-free choice priced at thirty-three points and the buggy-context gap filed as misalignment's first operational measure -- seven concepts (1.2.854-1.2.860), no foundation laid, no held concept revised, no word coined, cluster AY extended (its sixth paper; the examination country's founding table for code, filed after its audit at Chapter 84 and its apparatus-cousin at Chapter 83), the infrastructure founding weighed under Chapter 84's restated condition and declined a third time, cluster J weighed and not joined (the grading verdict spent after the judged computation; the self-filter's verdict spent on the next model's curriculum, one stage up and one run later; the locus absent in both; the weighing testifies on Q288 as narrowed at Chapter 84; 1.2.716 remains J's only resident mechanism), a restructuring falls due with this filing (860 canonical concepts reach the line set by Pass #39), two claims by receipt (the house check at 88.1.3 -- five declarations, five pass, and twenty-eight hand checks; the author check at 88.1.6), queue rank 34 of the reference frontier, leg 31 of the network walk, a pre-processed pass, outside the pre-registered sample, no seal",
    "1.1.1/1.1.1/88.1.3": "Paper 070 house check: the work's internal arithmetic recomputed by Emise on 2026-11-25 against the held text and its extracted tables (five declarations through the house pre-processor, five pass -- the five tables' shapes standing, the arm's cells emptied on this dialect and the numerics worked by hand; and twenty-eight hand checks -- Table 1 monotone in the budget on all thirteen rows and the Codex ladder strictly increasing in size at every budget, the prose's roundings of the table exact where they are roundings, Table 2's filtered pass@1 above its raw pass@100 on the introductory tier, all eighteen timeout-inclusive brackets at or above their plain cells, Figure 1 and Section 1 in exact agreement, and the pass@k estimator's unbiasedness re-run in simulation, the naive plug-in underestimating in every regime -- with five lines the check working as designed against the work's own pages: the abstract's GPT-J figure against the table, its sampling headline without a cell, Section 3.4's coarse equivalences, its truncated GPT-Neo figure, and the examination's two sizes, 164 and 158), no model run from this desk, the generation scores attributed",
    "1.1.1/1.1.1/88.1.6": "Paper 070 author check (charter rule 15): no phext tie and no use without naming found, by checks Emise ran at intake; all fifty-eight authors new to the book, entered fresh at 1.5.6 -- the largest byline the tracker has taken in",''',
    "claim_tighten 88")

E69 = '''        "1.1.1/1.1.1/87.1.6": "the checks recorded in the scroll itself, run by Emise 2026-11-25 (the held paper text scanned entire for 'phext', 'phextura', 'Exocortex', 'Mirrorborn', 'CYOA', 'SBOR', 'Bickford', 'scroll' and 'coordinate' -- all zero; the built tracker scanned for all three names -- 'Ting Chen' and 'Geoffrey Hinton' zero each, the surnames Chen and Zhang crowds of other people and bylines, 'Ruixiang Zhang' five times as Paper 038's own record; Will's Twitter archive of 2026-11-21 searched entire as data -- neither new name and none of the work's phrases, 'Geoffrey Hinton' four times in quoted Nobel coverage; the web searched twice, the authors with the work and with phext, Bickford and Exocortex -- no tie)",'''
rep(E69, E69 + '''
        "1.1.1/1.1.1/88.1.3": "Emise's own recomputation of 2026-11-25 over the held text (1,189,807 bytes of HTML, sha256 8d80a7f1...) and its extracted tables, the declarations run through the house pre-processor's harness (run record checkfile_run.txt) and the hand work by verify_tables.py, recorded at 88.1.3 of the built phext",
        "1.1.1/1.1.1/88.1.6": "the checks recorded in the scroll itself, run by Emise 2026-11-25 (the held paper text scanned entire for 'phext', 'phextura', 'Exocortex', 'Mirrorborn', 'CYOA', 'SBOR', 'Bickford', 'scroll' and 'coordinate' -- all zero; the built tracker scanned for all fifty-eight names -- zero each; Will's Twitter archive of 2026-11-21 searched entire as data -- eight of the names as mention records and quoted public discourse about public figures, none tied to phext, the other fifty zero; the web searched twice, the authors with the work and with phext, Bickford and Exocortex -- no tie)",''',
    "override_evidence 88")

P.write_text(s, encoding="utf-8")
print("extractor updated for Paper 070")
