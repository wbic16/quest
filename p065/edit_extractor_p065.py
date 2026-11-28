#!/usr/bin/env python3
"""Extractor edits for Paper 065. Mirrors edit_extractor_p064.py.
EXPECTED_SHA is the Phase A build; after the section-4 regen
and rebuild it is re-pointed at the final sha and the extractor
re-run (the standing flow). The registry-accuracy proof leg is
the TLUF solver (check + preserve), Lean being exiled by
Will's ruling of 2026-11-24."""
import sys
P = "/home/hatch/workspace/research-tracker/epistemic/extract_registry.py"
src = open(P, encoding="utf-8").read()
def rep(old, new, name):
    global src
    n = src.count(old)
    if n != 1:
        print(f"FAIL {name}: {n}"); sys.exit(1)
    src = src.replace(old, new, 1); print("ok", name)

SRC65 = ("Paper 065 (Gao, Tow, Abbasi, Biderman, Black, DiPofi, "
         "Foster, Golding, Hsu, Le Noac'h, Li, McDonell, "
         "Muennighoff, Ociepa, Phang, Reynolds, Schoelkopf, "
         "Skowron, Sutawika, Tang, Thite, Wang, Wang & Zou, "
         "'A framework for few-shot language model evaluation', "
         "the LM Evaluation Harness, Zenodo deposit v0.4.0, "
         "DOI 10.5281/zenodo.10256836, deposited 2023-12-04)")

rep('EXPECTED_SHA = "5eb1cbbe40d08cbfc18f507039e58c68f03a05c71b424c84c86eb22d71ded8dc"',
    'EXPECTED_SHA = "39245ff82763e469a777964363544e7f213958d9b3877725dd272664f161d8bd"',
    "sha")
rep('    82: "Paper 064 (Zhu, Zhang, Li, Shi, Duan, Wang, Zhou, Banerjee & Qin, \'Beyond Parameters: Exploring Virtual Logic Depth for Scaling Laws\', arXiv:2506.18233v3, submitted 2025-06-23)",',
    '    82: "Paper 064 (Zhu, Zhang, Li, Shi, Duan, Wang, Zhou, Banerjee & Qin, \'Beyond Parameters: Exploring Virtual Logic Depth for Scaling Laws\', arXiv:2506.18233v3, submitted 2025-06-23)",\n    83: "' + SRC65 + '",',
    "chapter source")
rep('''    if scroll_no <= 820:
        return "Paper 064 (Zhu, Zhang, Li, Shi, Duan, Wang, Zhou, Banerjee & Qin, 'Beyond Parameters: Exploring Virtual Logic Depth for Scaling Laws', arXiv:2506.18233v3, submitted 2025-06-23)"''',
    '''    if scroll_no <= 820:
        return "Paper 064 (Zhu, Zhang, Li, Shi, Duan, Wang, Zhou, Banerjee & Qin, 'Beyond Parameters: Exploring Virtual Logic Depth for Scaling Laws', arXiv:2506.18233v3, submitted 2025-06-23)"
    if scroll_no <= 827:
        return "''' + SRC65 + '"',
    "concept source")

ov83_13 = '''    "1.1.1/1.1.1/83.1.3": (
        "True",
        "verified",
        "The house check for Paper 065, run by Emise 2026-11-25: "
        "the work's own claims recomputed against the held "
        "deposit itself, by declaration through the house "
        "pre-processor's check harness (p065.check -- "
        "twenty-nine declarations, twenty-nine pass, the "
        "harness's arith grammar evaluating each expression "
        "entire under the amendment of EE 629; the deposit's "
        "zip verified byte-for-byte against the Zenodo "
        "record's own stated md5 before any count was taken: "
        "1,805,987 bytes, md5 1edd09dc16ff3deda2f77b9efddd670; "
        "the record's version v0.4.0 and date 2023-12-04; the "
        "README's 'over 60 standard academic benchmarks' "
        "against 67 task directories, and its 'hundreds of "
        "subtasks and variants' against 1,459 distinct task "
        "names and 65 group names across 1,501 task YAML "
        "files, 1,432 of them parseable by a plain YAML "
        "reader; the tree census closing at 2,442 files, its "
        "six largest kinds summing to 2,058; seven model "
        "backends; the model API's two loglikelihood "
        "definitions and one generate_until; the acc_norm "
        "division by character length at its one place in the "
        "task API; the janitor's 13-gram width as filed; the "
        "library against the book's queue -- GSM8K (rank 36) "
        "present in three files, AIME, HumanEval, MBPP and "
        "OlympiadBench occurring zero times; the citation "
        "forms closing as differences, 24 - 17 = 7 and "
        "30 - 24 = 6) -- as recorded at 83.1.3, where no "
        "model was run from this desk and every score the "
        "harness exists to produce stands attributed, the "
        "deposit's three-way citation disagreement and the "
        "version-of-record library's absences are carried as "
        "caveats at 83.1.4 with the declarations stating the "
        "recomputations, and the hand work (the artifact "
        "census p065/census_artifact.py -- the tree and "
        "library counts the declarations read, its first "
        "inline count of 841 task names superseded by the "
        "parsed 1,459 recorded in the script; the "
        "pre-processor's references and frontier legs "
        "returning 0 on the README, its library classified "
        "by hand at 83.3.1) is recorded as hand work",
    ),
'''
ov83_16 = '''    "1.1.1/1.1.1/83.1.6": (
        "True",
        "verified",
        "The author check for Paper 065, run by Emise "
        "2026-11-25 under charter rule 15: the held deposit "
        "scanned entire, all 2,442 files (no 'phext', "
        "'phextura', 'Exocortex', 'Mirrorborn', 'CYOA', "
        "'SBOR' or 'Bickford'; 'scroll' 36 times, every one "
        "the SCROLLS benchmark's name; 'coordinate' 39 "
        "times, BLiMP's coordinate structure, BBH's geometry "
        "and the model-written evaluations' prompts -- the "
        "ordinary words of the field, none of it Will's "
        "addressing); the built tracker scanned for all "
        "twenty-four names (twenty-three zero; Stella "
        "Biderman standing from Paper 062, the harness "
        "already named in that chapter's bibliography; the "
        "book's Gao is Weihao Gao of Paper 039, its Zous and "
        "Lis other people and bylines, and 'Muennighoff', "
        "'Sutawika', 'Schoelkopf' and 'Phang' absent even as "
        "surnames); Will's Twitter archive (export of "
        "2026-11-21) searched entire as data (77,512 texts; "
        "all twenty-four names and the work's title zero in "
        "tweets and likes; 'EleutherAI' four times, naming "
        "none of the twenty-four and no term of Will's); the "
        "web searched twice, the authors with the work and "
        "with phext, Bickford and Exocortex (no tie in "
        "either; the first surfaces the deposit, its "
        "documentation and independent walkthroughs, the "
        "second the collective's public record entire)",
    ),
'''
rep('    "1.1.1/1.1.1/1.2.270": (',
    ov83_13 + ov83_16 + '    "1.1.1/1.1.1/1.2.270": (',
    "overrides")

ct82_16_tail = '''    "1.1.1/1.1.1/82.1.6": "Paper 064 author check (charter rule 15): no phext tie and no use without naming found, by checks Emise ran at intake; all nine authors new to the book, entered fresh at 1.5.6",'''
ct_new = '''
    "1.1.1/1.1.1/83.1.1": "Paper 065 delta: the evaluation harness (Gao et al.) -- the Language Model Evaluation Harness filed in itself: the benchmark as a configuration, the model as three requests, the seeded few-shot draw, the length-normalized choice, the decontamination pass, the bootstrap error bar -- seven concepts (1.2.821-1.2.827), no foundation laid, no held concept revised, no word coined, cluster AY extended (its fourth paper; the examination's apparatus, the grader detached from every table and made general), cluster J weighed and not joined (the harness consults the key at grading, after the judged computation ends, never inside it; 1.2.716 remains J's only resident mechanism), Restructuring Pass #38 falling due in this taking-in (the trigger of 820 canonical concepts reached at Paper 064; five merges weighed and held apart, no splits, none retired; next due Paper 070 or 840), two claims by receipt (the house check against the held deposit at 83.1.3 -- twenty-nine declarations, twenty-nine pass; the author check at 83.1.6), queue rank 29 of the reference frontier, leg 26 of the network walk, a pre-processed pass, outside the pre-registered sample, no seal",
    "1.1.1/1.1.1/83.1.3": "Paper 065 house check: the work's claims recomputed by Emise on 2026-11-25 against the held deposit itself (the Zenodo v0.4.0 zip verified by the record's own md5; twenty-nine declarations through the house pre-processor, twenty-nine pass -- the README's size claims against 67 task directories and 1,459 task names, the tree census closing at 2,442 files, the interface's three requests and the acc_norm line in the code held by hash, GSM8K present and AIME, HumanEval, MBPP and OlympiadBench absent among the 1,501 task files), the artifact census recorded as hand work, no model run from this desk",
    "1.1.1/1.1.1/83.1.6": "Paper 065 author check (charter rule 15): no phext tie and no use without naming found, by checks Emise ran at intake; twenty-three authors new to the book, entered fresh at 1.5.6; Stella Biderman returning from Paper 062, her vector updated not redrawn",'''
rep(ct82_16_tail, ct82_16_tail + ct_new, "claim_tighten")

ev82_tail = ''''virtual logic depth' zero in tweets and likes; the web searched twice, the authors with the paper and with phext, Bickford and Exocortex -- no tie)",'''
ev_new = '''
        "1.1.1/1.1.1/83.1.3": "Emise's own recomputation of 2026-11-25 over the held deposit (Zenodo v0.4.0, zip 1,805,987 bytes, md5 1edd09dc... as the record states, sha256 a0cbd6cd...), the declarations run through the house pre-processor's harness (run record checkfile_run.txt), the code files held by their hashes, recorded at 83.1.3 of the built phext",
        "1.1.1/1.1.1/83.1.6": "the checks recorded in the scroll itself, run by Emise 2026-11-25 (the held deposit scanned entire for 'phext', 'phextura', 'Exocortex', 'Mirrorborn', 'CYOA', 'SBOR', 'Bickford', 'scroll' and 'coordinate' -- the last two only in their ordinary field senses, the SCROLLS benchmark and coordinate structure; the built tracker scanned for all twenty-four names -- twenty-three zero, Biderman standing from Paper 062; Will's Twitter archive of 2026-11-21 searched entire as data -- 77,512 texts, all twenty-four names and the title zero in tweets and likes; the web searched twice, the authors with the work and with phext, Bickford and Exocortex -- no tie)",'''
rep(ev82_tail, ev82_tail + ev_new, "override_evidence")

open(P, "w", encoding="utf-8").write(src)
print("extractor updated")
