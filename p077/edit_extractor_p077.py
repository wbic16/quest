#!/usr/bin/env python3
"""Paper 077 extractor edit: mirror of edit_extractor_p076.py.
EXPECTED_SHA re-pointed at the Phase A build (21fd680e...;
re-pointed again at the final build after the regen; counts
must be identical); CHAPTER_SOURCE line 95; the concept_source
branch for 1.2.902-1.2.907; OVERRIDES tuples for 95.1.3 and
95.1.6 (anchored on Paper 076's override tail, the entry now
standing before 1.2.270); CLAIM_TIGHTEN entries for 95.1.1,
95.1.3, 95.1.6; override_evidence entries for 95.1.3 and
95.1.6. Evidence strings keep arXiv identifiers and
version-shaped tokens out (the phextura converter reads
version-shaped tokens as coordinates). Every anchor
count-asserted unique before replacing."""
import pathlib, sys
P = pathlib.Path("/home/hatch/workspace/research-tracker/epistemic/extract_registry.py")
s = P.read_text(encoding="utf-8")
def rep(old, new, name):
    global s
    n = s.count(old)
    if n != 1:
        print(f"FAIL {name}: {n} occurrences"); sys.exit(1)
    s = s.replace(old, new, 1); print("ok", name)

rep('EXPECTED_SHA = "522bb4f408c85d20493f640a75378b6d3ef5e860a885b86a90b322f5f1d658bd"',
    'EXPECTED_SHA = "21fd680e6bb237c473a1889ccc06b02b81b856a99d704c867a3c02b66bb6d907"',
    "EXPECTED_SHA")

rep('''    94: "Paper 076 (Dehghani et al., 'Universal Transformers', arXiv:1807.03819v3, submitted 2018-07-10)",''',
    '''    94: "Paper 076 (Dehghani et al., 'Universal Transformers', arXiv:1807.03819v3, submitted 2018-07-10)",
    95: "Paper 077 (Zellers et al., 'HellaSwag: Can a Machine Really Finish Your Sentence?', arXiv:1905.07830v1, submitted 2019-05-19)",''',
    "chapter source 95")

rep('''    if scroll_no <= 901:
        return "Paper 076 (Dehghani et al., 'Universal Transformers', arXiv:1807.03819v3, submitted 2018-07-10)"''',
    '''    if scroll_no <= 901:
        return "Paper 076 (Dehghani et al., 'Universal Transformers', arXiv:1807.03819v3, submitted 2018-07-10)"
    if scroll_no <= 907:
        return "Paper 077 (Zellers et al., 'HellaSwag: Can a Machine Really Finish Your Sentence?', arXiv:1905.07830v1, submitted 2019-05-19)"''',
    "concept source branch")

OVR_TAIL = '''        "a patent naming the five as inventors)",
    ),
    "1.1.1/1.1.1/1.2.270": ('''
OVR_NEW = '''        "a patent naming the five as inventors)",
    ),
    "1.1.1/1.1.1/95.1.3": (
        "True",
        "verified",
        "The house check for Paper 077, run by Emise "
        "2026-11-25: the work's internal arithmetic "
        "recomputed against the held text -- by declaration "
        "through the house pre-processor's check harness "
        "(p077.check -- forty-four declarations, "
        "forty-four pass: the construction counts and "
        "split sums; the ending-only slip at 11.9; the "
        "results table's overall column as the mean of "
        "its parts, exact on three rows and within half "
        "a grain on the rest, the source-weighted "
        "closings beside it; the caption's two gap "
        "claims; the frozen-encoder ablation's 4.3 on "
        "the test fold; the transfer twelve by "
        "derivation; the billion hours at 114,155 "
        "years; the load-bearing sentences present) -- "
        "and by hand (verify_tables.py: twenty-six "
        "checks, twenty-six pass -- the results table's "
        "rows read against the held text where the "
        "tables arm dropped the strongest model's row "
        "entire and shifted its sibling's, the split-mean "
        "closings cell by cell with the one designed "
        "residual, the example figure's prediction "
        "shares summing to a hundred on all three "
        "examples, the designed negative's two halves) "
        "-- with one designed negative (the appendix's "
        "five endings against the models' four-way "
        "task) and two designed tensions (one table cell "
        "a full grain below its split mean; the "
        "filtering figure's caption against its own "
        "section's text on the one-sentence limit) -- "
        "as recorded at 95.1.3, where no model was run "
        "from this desk and every score stands "
        "attributed, the figure-carried numbers and the "
        "one over-broad comparison sentence carried as "
        "caveats at 95.1.4, and the hand work recorded "
        "as hand work",
    ),
    "1.1.1/1.1.1/95.1.6": (
        "True",
        "verified",
        "The author check for Paper 077, run by Emise "
        "2026-11-25 under charter rule 15: the held paper "
        "text scanned entire (53,467 characters; no "
        "'phext', 'phextura', 'exocortex', 'mirrorborn', "
        "'cyoa', 'sbor', 'bickford', 'scroll' or "
        "'coordinate' -- all nine terms zero); the built "
        "tracker scanned for all five names (Farhadi zero "
        "times in any form, entering the book new; "
        "Zellers twice in full, Holtzman three times, "
        "Bisk four times, Choi eight times, every "
        "standing their own earlier filings entire, the "
        "four returning as those works' co-authors); "
        "Will's Twitter archive (export of 2026-11-21) "
        "searched entire as data (no author's full name, "
        "and not the work's name in either case; the "
        "'swag' standings the slang word entire); the "
        "web searched twice, the authors with the work "
        "and with phext, exocortex and mirrorborn (no "
        "tie in either; the first surfaces the paper, "
        "its arXiv record, its conference anthology form "
        "and its reviewers)",
    ),
    "1.1.1/1.1.1/1.2.270": ('''
rep(OVR_TAIL, OVR_NEW, "overrides 95")

T94 = '''    "1.1.1/1.1.1/94.1.6": "Paper 076 author check (charter rule 15): no phext tie and no use without naming found, by checks Emise ran at intake; four authors new to the book, entered fresh at 1.5.6; one returning from Papers 070 and 072, his vector drawn in this chapter's researchers entry from his Paper 072 balance carried forward on the standing basis",'''
rep(T94, T94 + '''
    "1.1.1/1.1.1/95.1.1": "Paper 077 delta: the HellaSwag paper (Zellers et al.) -- the examination rebuilt against its solver: the predecessor's makers return a year after BERT solved their table, run the context-free controls that price the artifact, and rebuild with generated negatives kept only where BERT-Large itself cannot tell them from the real endings, at the Goldilocks length -- six concepts (1.2.902-1.2.907), one held concept revised (1.2.884, the adversarial filter, gaining its parent algorithm's founding form from this work's appendices, standing between the predecessor's stylistic ensemble and AfLite's light form), no foundation laid, no word coined, cluster AY extended (its twelfth paper; the country's first full co-evolving benchmark, the examination as a succession of tables each rebuilt against the last one's solver), the infrastructure founding weighed under Chapter 84's restated condition and declined a ninth time, cluster J weighed a twenty-fourth time and not joined (the filter's and the validators' verdicts spent at construction, before any judged computation exists; the human majority vote the key itself; the four-way scorer consulting no reference, each ending priced by the examined's own encoding and compared at grading; the weighing testifies on Q288 as narrowed at Chapter 84 and leaves Q323's shape untouched; 1.2.716 remains J's only resident), no restructuring due (907 canonical concepts; Pass #42 set the next trigger at Paper 090 or 920 concepts), two claims by receipt (the house check at 95.1.3 -- forty-four declarations, forty-four pass, and twenty-six hand checks, one of them the designed negative; the author check at 95.1.6), queue rank 41 of the reference frontier, leg 38 of the network walk, a pre-processed pass, outside the pre-registered sample, no seal",
    "1.1.1/1.1.1/95.1.3": "Paper 077 house check: the work's internal arithmetic recomputed by Emise on 2026-11-25 against the held text (forty-four declarations through the house pre-processor, forty-four pass -- the construction counts and split sums, the 11.9-point ending-only slip, the results table's overall column as its parts' mean with the source-weighted closings beside it, the caption's two gap claims, the frozen-encoder ablation's test-fold 4.3, the transfer twelve by derivation, the billion hours at 114,155 years, the load-bearing sentences present; and twenty-six hand checks -- the results table's rows read cell-for-cell against the held text where the tables arm dropped or shifted them, the split-mean closings with the one designed residual, the example figure's prediction shares, the designed negative's two halves -- with the check working as designed against the work's own pages: the appendix's five endings against the four-way task it calls the same, one table cell a tenth below its split mean, and the filtering figure's caption against its own section's text), no model run from this desk, the scores attributed",
    "1.1.1/1.1.1/95.1.6": "Paper 077 author check (charter rule 15): no phext tie and no use without naming found, by checks Emise ran at intake; one author new to the book, entered fresh at 1.5.6; four returning -- Zellers and Bisk from Paper 074, Holtzman from Paper 067, Choi from Papers 074 and 075 -- their vectors drawn or updated in this chapter's researchers entry on the standing basis",''',
    "claim_tighten 95")

E94 = '''        "1.1.1/1.1.1/94.1.6": "the checks recorded in the scroll itself, run by Emise 2026-11-25 (the held paper text scanned entire for 'phext', 'phextura', 'exocortex', 'mirrorborn', 'cyoa', 'sbor', 'bickford' and 'scroll' -- all zero, 'coordinate' once in the work's own phrase; the built tracker scanned for all five names -- three zero, one standing only as this work's citations, one standing only as Papers 070's and 072's filings entire, the one returning as their co-author; Will's Twitter archive of 2026-11-21 searched entire as data -- no author's name, and not the work's name; the web searched twice, the authors with the work and with phext, exocortex and mirrorborn -- no tie)",'''
rep(E94, E94 + '''
        "1.1.1/1.1.1/95.1.3": "Emise's own recomputation of 2026-11-25 over the held text (169,894 bytes of HTML) and its extracted tables, the declarations run through the house pre-processor's harness (run record checkfile_run.txt) and the hand work by verify_tables.py, recorded at 95.1.3 of the built phext",
        "1.1.1/1.1.1/95.1.6": "the checks recorded in the scroll itself, run by Emise 2026-11-25 (the held paper text scanned entire for 'phext', 'phextura', 'exocortex', 'mirrorborn', 'cyoa', 'sbor', 'bickford', 'scroll' and 'coordinate' -- all zero; the built tracker scanned for all five names -- one zero entire, four standing only as their own earlier filings, the four returning as those works' co-authors; Will's Twitter archive of 2026-11-21 searched entire as data -- no author's name, and not the work's name in either case; the web searched twice, the authors with the work and with phext, exocortex and mirrorborn -- no tie)",''',
    "override_evidence 95")

P.write_text(s, encoding="utf-8")
print("extractor updated for Paper 077")
