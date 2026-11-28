#!/usr/bin/env python3
"""Extractor edits for Paper 057. Mirrors edit_extractor_p056.py.
EXPECTED_SHA is the Phase A build; after Phase B the driver
re-points it at the final sha. The registry-accuracy proof leg
is the TLUF solver (check + preserve), Lean being exiled by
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

SRC57 = ("Paper 057 (He, Luo, Bai, Hu, Thai, Shen, Hu, Han, "
         "Huang, Zhang, Liu, Qi, Liu & Sun, 'OlympiadBench: A "
         "Challenging Benchmark for Promoting AGI with "
         "Olympiad-Level Bilingual Multimodal Scientific "
         "Problems', arXiv:2402.14008v2, "
         "submitted 2024-02-21)")

rep('EXPECTED_SHA = "76b9d7ebc2e73054b87215692d3b39915944d8c86ae6d9a8466b320998eb1b5c"',
    'EXPECTED_SHA = "734e990cd5c1d0c7ee07bd3756d817bd3fa41b6340a8ed902f3ed9c1b6a44f04"',
    "sha")
rep('submitted 2023-09-07)",',
    'submitted 2023-09-07)",\n    75: "' + SRC57 + '",',
    "chapter source")
rep('''    if scroll_no <= 756:
        return "Paper 056 (Chuang, Xie, Luo, Kim, Glass & He, 'DoLa: Decoding by Contrasting Layers Improves Factuality in Large Language Models', arXiv:2309.03883v1, submitted 2023-09-07)"''',
    '''    if scroll_no <= 756:
        return "Paper 056 (Chuang, Xie, Luo, Kim, Glass & He, 'DoLa: Decoding by Contrasting Layers Improves Factuality in Large Language Models', arXiv:2309.03883v1, submitted 2023-09-07)"
    if scroll_no <= 768:
        return "''' + SRC57 + '"',
    "concept source")

ov75_13 = '''    "1.1.1/1.1.1/75.1.3": (
        "True",
        "verified",
        "The house check for Paper 057, run by Emise 2026-11-25: "
        "the paper's printed arithmetic recomputed from the held "
        "text and the held dataset, by declaration through the "
        "house pre-processor's check harness (one hundred "
        "thirty-seven checks, one hundred thirty-seven pass, "
        "none at tension, none failing: the artifact census -- "
        "8,476 rows, mathematics 6,142, physics 2,334, English "
        "2,125, Chinese 6,351, open-ended 6,728, theorem-proving "
        "1,748, multimodal 4,869 with mathematics 2,911 and "
        "physics 1,958; all twenty-two subfield counts of "
        "Table 9; the answer-type census closing on 6,728; "
        "Table 4's headline averages recomputed as "
        "micro-averages over the artifact's subset sizes -- "
        "GPT-4V 21.70, 10.74 and 17.97, the text-only block "
        "31.01, 32.00, 16.24 and 16.24, DeepSeekMath 18.09; "
        "Table 5's competition counts summing to 2,403; "
        "Table 8's rows micro-averaging to 12.99 and 11.44 "
        "against Table 4's 12.71 and 12.29; the five-times "
        "ratios 5.25 against Yi-VL-34B and 4.92 against "
        "LLaVA-NeXT-34B) -- as recorded at 75.1.3, where the "
        "two hand fallbacks (the parquet census by kept script, "
        "no harness shape reading parquet; the reference count "
        "of 53 by heading scan, the refs leg having returned "
        "zero on the unnumbered author-year list) are named "
        "as fallbacks.",
    ),
'''
ov75_16 = '''    "1.1.1/1.1.1/75.1.6": (
        "True",
        "verified",
        "The author check for Paper 057, run by Emise 2026-11-25 "
        "under charter rule 15: the held text scanned entire "
        "(the arXiv HTML's extracted text -- no 'phext', "
        "'phextura', 'Exocortex', 'Mirrorborn', 'CYOA', 'SBOR', "
        "'Bickford' or 'scroll'; 'coordinate' once, for polar "
        "coordinates); the built tracker scanned (all fourteen "
        "full names zero times; the surnames standing for "
        "others -- 'He' forty-five times, 'Luo' nine, 'Liu' "
        "seventy-nine, 'Zhang' eighty-three; 'Hu' and 'Qi' "
        "zero times as words); Will's Twitter archive "
        "(download of 2026-11-21) searched entire (all fourteen "
        "names and 'OlympiadBench' zero times in the tweets "
        "and the likes; 'Olympiad' three times in the likes, "
        "all generic); the web searched twice, the work's "
        "title and lead author with phext and the senior "
        "authors with phext (no tie in either).",
    ),
'''
rep('    "1.1.1/1.1.1/1.2.270": (',
    ov75_13 + ov75_16 + '    "1.1.1/1.1.1/1.2.270": (',
    "overrides")

ct74_16_tail = '''the six authors are new to the book, entered fresh at 1.5.6",'''
ct_new = '''
    "1.1.1/1.1.1/75.1.1": "Paper 057 delta: OlympiadBench (He, Luo, Bai, Hu, Thai, Shen, Hu, Han, Huang, Zhang, Liu, Qi, Liu & Sun) -- a benchmark artifact of 8,476 olympiad-level problems in mathematics and physics, English and Chinese, every problem carrying its expert solution, graded by a shipped automatic scoring pipeline over a five-type answer contract -- twelve concepts (1.2.757-1.2.768), no revision of held concepts, no foundation laid, no word coined, cluster AY extended (its second paper: the answer key grown to a table with solutions, annotations and its own grader), cluster J weighed and not joined (the pipeline's verdicts are spent at grading, after the judged computation ends; 1.2.716 remains J's only resident mechanism), Restructuring Pass #35 falling due in this taking-in (768 canonical concepts crossing the 760 line set at Pass #34; five merges weighed and held apart, no splits, none retired; next due Paper 060 or 780), two claims by receipt (the recomputed artifact census and averages at 75.1.3; the author check at 75.1.6), queue rank 21 of the reference frontier, leg 18 of the network walk and its fourth pre-processed pass, outside the pre-registered sample, no seal",
    "1.1.1/1.1.1/75.1.3": "Paper 057 house check: the paper's printed arithmetic recomputed from the held text and the held dataset by Emise on 2026-11-25, by declaration through the house pre-processor (one hundred thirty-seven checks, one hundred thirty-seven exact, none at tension, none failing: the artifact census against Table 2 and Table 9; the answer-type census; the micro-average recomputations of Table 4's headline rows; the caveat arithmetic of Tables 5 and 8 and the five-times claim), the parquet census and the reference count standing as named hand fallbacks",
    "1.1.1/1.1.1/75.1.6": "Paper 057 author check (charter rule 15): no phext tie and no use without naming found, by checks Emise ran at intake; none of the fourteen names occurs in the built tracker before this chapter, their surnames standing there only for other people; in Will's Twitter archive the names and 'OlympiadBench' are absent; the fourteen authors are new to the book, entered fresh at 1.5.6",'''
rep(ct74_16_tail, ct74_16_tail + ct_new, "claim_tighten")

ev74_16_tail = '''the six names and 'DoLa' zero times in tweets and likes; the web searched twice, the work's authors with phext and the work's title with phext -- no tie)",'''
ev_new = '''
        "1.1.1/1.1.1/75.1.3": "Emise's own recomputation of 2026-11-25 over the paper's held text (the arXiv HTML rendering, 230,781 bytes, sha256 272aac77...) and the held dataset (eighteen parquet configurations from the benchmark's Hugging Face home, counted row by row by a kept script), the checkfile's one hundred thirty-seven declarations run through the house pre-processor's harness, the run record kept with the taking-in, recorded at 75.1.3 of the built phext",
        "1.1.1/1.1.1/75.1.6": "the checks recorded in the scroll itself, run by Emise 2026-11-25 (the held text scanned entire for 'phext', 'phextura', 'Exocortex', 'Mirrorborn', 'CYOA', 'SBOR', 'Bickford', 'scroll' and 'coordinate' -- no term of Will's, the one 'coordinate' being polar coordinates; the built tracker scanned for the fourteen names -- all zero times, their surnames present only for others, 'Hu' and 'Qi' absent as words; Will's Twitter archive of 2026-11-21 searched -- the fourteen names and 'OlympiadBench' zero times in tweets and likes, 'Olympiad' three times in the likes, all generic; the web searched twice, the work's title and lead author with phext and the senior authors with phext -- no tie)",'''
rep(ev74_16_tail, ev74_16_tail + ev_new, "override_evidence")

open(P, "w", encoding="utf-8").write(src)
print("extractor updated")
