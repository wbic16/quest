#!/usr/bin/env python3
"""Paper 078 extractor edit: mirror of edit_extractor_p077.py.
EXPECTED_SHA re-pointed at the Phase A build (6b60aa21...;
re-pointed again at the final build after the regen; counts
must be identical); CHAPTER_SOURCE line 96; the concept_source
branch for 1.2.908-1.2.913; OVERRIDES tuples for 96.1.3 and
96.1.6 (anchored on Paper 077's override tail, the entry now
standing before 1.2.270); CLAIM_TIGHTEN entries for 96.1.1,
96.1.3, 96.1.6; override_evidence entries for 96.1.3 and
96.1.6. Evidence strings keep arXiv identifiers and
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

rep('EXPECTED_SHA = "1c09997b26d9af665b055755fa6fb4bb45a3d3c60a796ce7d7215831dfafd61c"',
    'EXPECTED_SHA = "6b60aa21ffc90069d5b09044092e988db71127ba1af2cdfb10194af1d18b05d7"',
    "EXPECTED_SHA")

rep('''    95: "Paper 077 (Zellers et al., 'HellaSwag: Can a Machine Really Finish Your Sentence?', arXiv:1905.07830v1, submitted 2019-05-19)",''',
    '''    95: "Paper 077 (Zellers et al., 'HellaSwag: Can a Machine Really Finish Your Sentence?', arXiv:1905.07830v1, submitted 2019-05-19)",
    96: "Paper 078 (Clark et al., 'Think you have Solved Question Answering? Try ARC, the AI2 Reasoning Challenge', arXiv:1803.05457v1, submitted 2018-03-14)",''',
    "chapter source 96")

rep('''    if scroll_no <= 907:
        return "Paper 077 (Zellers et al., 'HellaSwag: Can a Machine Really Finish Your Sentence?', arXiv:1905.07830v1, submitted 2019-05-19)"''',
    '''    if scroll_no <= 907:
        return "Paper 077 (Zellers et al., 'HellaSwag: Can a Machine Really Finish Your Sentence?', arXiv:1905.07830v1, submitted 2019-05-19)"
    if scroll_no <= 913:
        return "Paper 078 (Clark et al., 'Think you have Solved Question Answering? Try ARC, the AI2 Reasoning Challenge', arXiv:1803.05457v1, submitted 2018-03-14)"''',
    "concept source branch")

OVR_TAIL = '''        "and its reviewers)",
    ),
    "1.1.1/1.1.1/1.2.270": ('''
OVR_NEW = '''        "and its reviewers)",
    ),
    "1.1.1/1.1.1/96.1.3": (
        "True",
        "verified",
        "The house check for Paper 078, run by Emise "
        "2026-11-25: the work's internal arithmetic "
        "recomputed against the held text -- by declaration "
        "through the house pre-processor's check harness "
        "(p078.check -- thirty-seven declarations, "
        "thirty-seven pass: the partition table closing "
        "entire under every decomposition; the grade "
        "counts closing; the appendix's twenty-one source "
        "counts closing on both sets, the largest "
        "supplier's cells summing to its share; the "
        "corpus-mining example's 720 queries; the "
        "vocabulary ratios under both readings of the "
        "footnote's list, both printing as the claimed "
        "figure; the designed fragments present verbatim "
        "and the duplicated word counted exactly twice; "
        "the tables arm's shapes) -- and by hand "
        "(verify_tables.py: the grade table's fourteen "
        "percentages recomputing to the printed grain "
        "with zero deviation and its columns summing as "
        "printed; the results table's Challenge column "
        "ascending as printed, its largest excess over "
        "the random score +2.09 inside the printed 95% "
        "interval of 2.5, one score below the interval's "
        "lower edge as underperformance; the Easy band's "
        "exceptions enumerated; the footnote list at "
        "eleven tokens and ten distinct words; the "
        "bibliography's duplicated entry confirmed; the "
        "largest supplier's share at 65.85%) -- with the "
        "designed items carried as questions (the "
        "contributions list counting its neural models "
        "as two and naming three, Q348; the duplicated "
        "word, Q349; the sixty-one percent, Q350; the "
        "atlas's unprinted sizes, Q351) -- as recorded "
        "at 96.1.3, where no solver was run from this "
        "desk and every score stands attributed, the "
        "sample-borne coverage figures and the unprinted "
        "atlas carried as caveats at 96.1.4, and the hand "
        "work recorded as hand work",
    ),
    "1.1.1/1.1.1/96.1.6": (
        "True",
        "verified",
        "The author check for Paper 078, run by Emise "
        "2026-11-25 under charter rule 15: the held paper "
        "text scanned entire (46,687 characters; no "
        "'phext', 'phextura', 'exocortex', 'mirrorborn', "
        "'cyoa', 'sbor', 'bickford', 'scroll' or "
        "'coordinate' -- all nine terms zero); the built "
        "tracker scanned for all seven names and all "
        "seven surnames (every one zero times in any "
        "form -- all seven authors new to the book "
        "entire, no returning vector to update, the "
        "queue's road to the work having run through a "
        "citing chapter's bibliography rather than its "
        "prose); Will's Twitter archive (export of "
        "2026-11-21) searched entire as data (no "
        "author's name in any form, and not the work's "
        "name in either of its forms; the archive's ARC "
        "standings the other ARC entire -- the "
        "abstraction corpus and its prize -- and the "
        "word itself); the web searched twice, the "
        "authors with the work and with phext, exocortex "
        "and mirrorborn (no tie in either; the surfaces "
        "are the work's own record and the authors' "
        "scholarly profiles)",
    ),
    "1.1.1/1.1.1/1.2.270": ('''
rep(OVR_TAIL, OVR_NEW, "overrides 96")

T95 = '''    "1.1.1/1.1.1/95.1.6": "Paper 077 author check (charter rule 15): no phext tie and no use without naming found, by checks Emise ran at intake; one author new to the book, entered fresh at 1.5.6; four returning -- Zellers and Bisk from Paper 074, Holtzman from Paper 067, Choi from Papers 074 and 075 -- their vectors drawn or updated in this chapter's researchers entry on the standing basis",'''
rep(T95, T95 + '''
    "1.1.1/1.1.1/96.1.1": "Paper 078 delta: the ARC paper (Clark et al.) -- the examination founded on failure: 7,787 grade-school science questions harvested from human standardized tests, partitioned by two simple solvers' joint failure into a Challenge Set and an Easy Set, published with a companion corpus of 14M science sentences no baseline can spend well enough to beat chance on the Challenge Set -- six concepts (1.2.908-1.2.913), no held concept revised, no foundation laid, no word coined, cluster AY extended (its thirteenth paper and its earliest-dated member; the founding partition of which the country's later adversarial filters are iterations; the third authorship mode, the harvested examination, beside the hand-written and crowd-written sets), the infrastructure founding weighed under Chapter 84's restated condition and declined a tenth time, cluster J weighed a twenty-fifth time and not joined (the partition's verdicts spent at construction, before any judged computation exists; the entailment conversion's scores spent inside the answering run but consulting retrieved evidence, never a reference answer, the examined scoring its own candidate; the weighing testifies on Q288 as narrowed at Chapter 84 and leaves Q323's shape untouched; 1.2.716 remains J's only resident), no restructuring due (913 canonical concepts; Pass #42 set the next trigger at Paper 090 or 920 concepts), two claims by receipt (the house check at 96.1.3 -- thirty-seven declarations, thirty-seven pass, and the hand checks beside them; the author check at 96.1.6), queue rank 42 of the reference frontier, leg 39 of the network walk, a pre-processed pass, outside the pre-registered sample, no seal",
    "1.1.1/1.1.1/96.1.3": "Paper 078 house check: the work's internal arithmetic recomputed by Emise on 2026-11-25 against the held text (thirty-seven declarations through the house pre-processor, thirty-seven pass -- the partition table closing entire under every decomposition, the grade counts closing with all fourteen percentages recomputing to the grain, the appendix source counts closing on both sets, the corpus-mining example, the vocabulary ratios under both readings of the footnote's list, the designed fragments present verbatim and the duplicated word counted twice, the tables arm's shapes; and the hand checks -- the results table's ordering, its confidence band read one-sided as the claim requires, the Easy band's exceptions, the bibliography's duplicated entry -- with the check working as designed against the work's own pages: the contributions list counting its neural models as two and naming three), no solver run from this desk, the scores attributed",
    "1.1.1/1.1.1/96.1.6": "Paper 078 author check (charter rule 15): no phext tie and no use without naming found, by checks Emise ran at intake; all seven authors new to the book, entered fresh at 1.5.6, none drawn -- no full name and no surname of any of the seven standing anywhere in the built tracker before this filing, the queue's road here having run through Chapter 56's bibliography rather than its prose",''',
    "claim_tighten 96")

E95 = '''        "1.1.1/1.1.1/95.1.6": "the checks recorded in the scroll itself, run by Emise 2026-11-25 (the held paper text scanned entire for 'phext', 'phextura', 'exocortex', 'mirrorborn', 'cyoa', 'sbor', 'bickford', 'scroll' and 'coordinate' -- all zero; the built tracker scanned for all five names -- one zero entire, four standing only as their own earlier filings, the four returning as those works' co-authors; Will's Twitter archive of 2026-11-21 searched entire as data -- no author's name, and not the work's name in either case; the web searched twice, the authors with the work and with phext, exocortex and mirrorborn -- no tie)",'''
rep(E95, E95 + '''
        "1.1.1/1.1.1/96.1.3": "Emise's own recomputation of 2026-11-25 over the held text (183,111 bytes of HTML) and its extracted tables, the declarations run through the house pre-processor's harness (run record checkfile_run.txt) and the hand work by verify_tables.py, recorded at 96.1.3 of the built phext",
        "1.1.1/1.1.1/96.1.6": "the checks recorded in the scroll itself, run by Emise 2026-11-25 (the held paper text scanned entire for 'phext', 'phextura', 'exocortex', 'mirrorborn', 'cyoa', 'sbor', 'bickford', 'scroll' and 'coordinate' -- all zero; the built tracker scanned for all seven names and all seven surnames -- all zero in any form, all seven new to the book entire; Will's Twitter archive of 2026-11-21 searched entire as data -- no author's name, and not the work's name in either form, its ARC standings the other ARC entire; the web searched twice, the authors with the work and with phext, exocortex and mirrorborn -- no tie)",''',
    "override_evidence 96")

P.write_text(s, encoding="utf-8")
print("extractor updated for Paper 078")
