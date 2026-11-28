#!/usr/bin/env python3
"""Extractor edits for Paper 063. Mirrors edit_extractor_p062.py.
EXPECTED_SHA is the Phase A build; after the section-4 regen
and rebuild it is re-pointed at the final sha and the extractor
re-run (the standing flow; Paper 062's distillation records
why). The registry-accuracy proof leg is the TLUF solver
(check + preserve), Lean being exiled by Will's ruling of
2026-11-24."""
import sys
P = "/home/hatch/workspace/research-tracker/epistemic/extract_registry.py"
src = open(P, encoding="utf-8").read()
def rep(old, new, name):
    global src
    n = src.count(old)
    if n != 1:
        print(f"FAIL {name}: {n}"); sys.exit(1)
    src = src.replace(old, new, 1); print("ok", name)

SRC63 = ("Paper 063 (O'Brien & Lewis, 'Contrastive Decoding "
         "Improves Reasoning in Large Language Models', "
         "arXiv:2309.09117v2, submitted 2023-09-17)")

rep('EXPECTED_SHA = "7e256c3bcc76b4f01e10187d50022dadb570b2da4fa9c82c28ace0d16a2dc703"',
    'EXPECTED_SHA = "ab36aa08c9779071e5d176e167176def7605bfa0f26fc5aac51572d2a048c107"',
    "sha")
rep('    80: "Paper 062 (Sanchez, Fan, Spangher, Levi, Ammanamanchi & Biderman, \'Stay on Topic with Classifier-Free Guidance\', arXiv:2306.17806v1, submitted 2023-06-30)",',
    '    80: "Paper 062 (Sanchez, Fan, Spangher, Levi, Ammanamanchi & Biderman, \'Stay on Topic with Classifier-Free Guidance\', arXiv:2306.17806v1, submitted 2023-06-30)",\n    81: "' + SRC63 + '",',
    "chapter source")
rep('''    if scroll_no <= 807:
        return "Paper 062 (Sanchez, Fan, Spangher, Levi, Ammanamanchi & Biderman, 'Stay on Topic with Classifier-Free Guidance', arXiv:2306.17806v1, submitted 2023-06-30)"''',
    '''    if scroll_no <= 807:
        return "Paper 062 (Sanchez, Fan, Spangher, Levi, Ammanamanchi & Biderman, 'Stay on Topic with Classifier-Free Guidance', arXiv:2306.17806v1, submitted 2023-06-30)"
    if scroll_no <= 816:
        return "''' + SRC63 + '"',
    "concept source")

ov81_13 = '''    "1.1.1/1.1.1/81.1.3": (
        "True",
        "verified",
        "The house check for Paper 063, run by Emise 2026-11-25: "
        "the paper's printed arithmetic recomputed by declaration "
        "through the house pre-processor's check harness "
        "(p063.check -- forty-seven declarations, forty-seven "
        "pass, every sum declared as a chain of two-term steps "
        "after a probe on this pass established that the harness's "
        "arith parser is positional: it evaluates a line's first "
        "binary operation and compares it against the line's "
        "third and fourth numeric tokens, so multi-term sums are "
        "not checked as written; the ranking table's beta = 0 row "
        "summing to 579.3 with mean 72.4125 against the printed "
        "72.4; the math table's row averages closing entire (the "
        "7B greedy row at 20.4, the 65B majority-vote row at 64.3 "
        "with MATH excluded by the paper's footnote); the clean "
        "deltas 56.8 - 51.0 = 5.8 and 29.8 - 23.8 = 6.0; the "
        "error census's sums 54 and 52; the sampled-generation "
        "gain 51.1 - 44.6 = 6.5; the bare FLOP ratio 1.5/65.2 = "
        "0.0230 (the printed 3.25% total being the paper's own "
        "appendix estimate, attributed); the FLAN-T5 gain 17.4 - "
        "16.4 = 1.0; the fully-trained amateur's harm 51.0 - "
        "49.9 = 1.1) -- as recorded at 81.1.3, where the results "
        "themselves, generation runs over the LLaMA family, are "
        "named as not rerunnable from this desk and stand "
        "attributed, the six printed summary numbers that "
        "disagree with their own rows (the ranking table's two "
        "guided-row averages, the two GSM8K deltas of Table 6, "
        "the two factual-recall deltas of Table 21) are carried "
        "as caveats at 81.1.4 with the declarations stating the "
        "recomputations, and the hand work (the full "
        "recomputation record p063/verify_tables.py; the "
        "bibliography's 36 references parsed and classified by "
        "p063/refs_frontier.py, the probable tier hand-verified "
        "by title identity) is recorded as hand work",
    ),
'''
ov81_16 = '''    "1.1.1/1.1.1/81.1.6": (
        "True",
        "verified",
        "The author check for Paper 063, run by Emise 2026-11-25 "
        "under charter rule 15: the held paper scanned entire "
        "(no 'phext', 'phextura', 'Exocortex', 'Mirrorborn', "
        "'CYOA', 'SBOR', 'Bickford' or 'scroll', and no "
        "'coordinate' either); the built tracker scanned for "
        "both names (Sean O'Brien zero under either apostrophe; "
        "Mike Lewis four times, all of them the book's own Paper "
        "061 filing of him; the surname's fourteen hits adding "
        "only bibliography bylines, Fan et al. 2018 and Li et al. "
        "2022 among them); Will's Twitter archive (export of "
        "2026-11-21) searched entire as data (77,512 texts; "
        "'Sean O'Brien', 'Mike Lewis', the word 'contrastive' "
        "and the paper's title zero in tweets and likes; the "
        "O'Brien hits are other people and the five 'Lewis' hits "
        "are C.S. Lewis, Daniel Day-Lewis and their like); the "
        "web searched twice, the authors with the paper and with "
        "phext, Bickford and Exocortex (no tie in either; the "
        "second surfaces unrelated same-name records entire)",
    ),
'''
rep('    "1.1.1/1.1.1/1.2.270": (',
    ov81_13 + ov81_16 + '    "1.1.1/1.1.1/1.2.270": (',
    "overrides")

ct80_16_tail = '''    "1.1.1/1.1.1/80.1.6": "Paper 062 author check (charter rule 15): no phext tie and no use without naming found, by checks Emise ran at intake; all six authors new to the book, entered fresh at 1.5.6",'''
ct_new = '''
    "1.1.1/1.1.1/81.1.1": "Paper 063 delta: contrastive decoding for reasoning (O'Brien & Lewis) -- Li et al.'s expert-amateur contrast carried from open-ended generation to chain-of-thought reasoning, in a logit-space reformulation ((1 + beta) x expert - beta x amateur on the alpha-masked set) whose probabilistic form is the expert's distribution perturbed by its ratio against the amateur -- nine concepts (1.2.808-1.2.816), no foundation laid, no held concept revised, no word coined, cluster AT extended through the contrast line (its seventeenth paper; the founding shape, two models, in its second filing, no new shape of reference), cluster J weighed and not joined (the generation mode steers; the ranking mode reads the signal out as a score but its evidence never leaves the model pair, where 1.2.716's judge consults a reference answer; 1.2.716 remains J's only resident mechanism), no restructuring due (next trigger Paper 065 or 820 concepts), two claims by receipt (the printed arithmetic recomputed at 81.1.3 -- forty-seven declarations, forty-seven pass; the author check at 81.1.6), queue rank 27 of the reference frontier, leg 24 of the network walk, a pre-processed pass, outside the pre-registered sample, no seal",
    "1.1.1/1.1.1/81.1.3": "Paper 063 house check: the paper's printed arithmetic recomputed by Emise on 2026-11-25 by declaration through the house pre-processor (forty-seven declarations, forty-seven pass -- the ranking table's beta = 0 row and the math table's averages exact; the clean deltas, error-census sums, sampled gain, FLOP ratio, FLAN-T5 gain and checkpoint-amateur harm recomputing as printed), the declarations written as two-term chains after this pass's probe found the harness's arith parser positional, the results themselves named at 81.1.1 as not rerunnable from this desk, the six disagreeing summary numbers carried as caveats at 81.1.4, and the full recomputation record and the bibliography's 36 references recorded as hand work",
    "1.1.1/1.1.1/81.1.6": "Paper 063 author check (charter rule 15): no phext tie and no use without naming found, by checks Emise ran at intake; O'Brien new to the book, entered fresh at 1.5.6; Lewis returning from Paper 061, his vector updated not redrawn",'''
rep(ct80_16_tail, ct80_16_tail + ct_new, "claim_tighten")

ev80_tail = '''the two 'Levi' hits being Levi-Civita; the web searched twice, the authors with the paper and with phext, Bickford and Exocortex -- no tie)",'''
ev_new = '''
        "1.1.1/1.1.1/81.1.3": "Emise's own recomputation of 2026-11-25 over the held paper (arXiv:2309.09117v2, HTML form, 202,249 bytes, sha256 1abf6511...), the declarations run through the house pre-processor's harness (run record checkfile_run.txt) after the grammar probe recorded at p063/probe_grammar.sh, recorded at 81.1.3 of the built phext",
        "1.1.1/1.1.1/81.1.6": "the checks recorded in the scroll itself, run by Emise 2026-11-25 (the held paper scanned entire for 'phext', 'phextura', 'Exocortex', 'Mirrorborn', 'CYOA', 'SBOR', 'Bickford', 'scroll' and 'coordinate' -- no term of Will's; the built tracker scanned for both names -- O'Brien zero under either apostrophe, Lewis four, all of them Paper 061's own filing; Will's Twitter archive of 2026-11-21 searched entire as data -- 77,512 texts, both names, the word 'contrastive' and the paper's title zero in tweets and likes, the O'Brien hits being other people and the five 'Lewis' hits C.S. Lewis, Daniel Day-Lewis and their like; the web searched twice, the authors with the paper and with phext, Bickford and Exocortex -- no tie)",'''
rep(ev80_tail, ev80_tail + ev_new, "override_evidence")

open(P, "w", encoding="utf-8").write(src)
print("extractor updated")
