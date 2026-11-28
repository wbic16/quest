#!/usr/bin/env python3
"""Paper 071 extractor edit: mirror of edit_extractor_p070.py,
written against the extractor's actual forms (verified
first-hand this pass): EXPECTED_SHA re-pointed at the Phase A
build (re-pointed again at the final build after the Section
4 regen; counts must be identical); CHAPTER_SOURCE line 89;
the concept_source branch for 1.2.861-1.2.867; OVERRIDES
tuples for 89.1.3 and 89.1.6; CLAIM_TIGHTEN entries for
89.1.1, 89.1.3, 89.1.6; override_evidence entries for 89.1.3
and 89.1.6. Evidence strings keep arXiv identifiers and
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

rep('EXPECTED_SHA = "e6dd795f19782c9d57ff04f983889c77a2a64041007aa9a387343a5f084e97bc"',
    'EXPECTED_SHA = "0ee2725a27344306de2559884753d5b644d66df1f688511e3dd0bdc3fa188850"',
    "EXPECTED_SHA")

rep('''    88: "Paper 070 (Chen et al., 'Evaluating Large Language Models Trained on Code', arXiv:2107.03374v2, submitted 2021-07-07)",''',
    '''    88: "Paper 070 (Chen et al., 'Evaluating Large Language Models Trained on Code', arXiv:2107.03374v2, submitted 2021-07-07)",
    89: "Paper 071 (Austin et al., 'Program Synthesis with Large Language Models', arXiv:2108.07732v1, submitted 2021-08-16)",''',
    "chapter source 89")

rep('''    if scroll_no <= 860:
        return "Paper 070 (Chen et al., 'Evaluating Large Language Models Trained on Code', arXiv:2107.03374v2, submitted 2021-07-07)"''',
    '''    if scroll_no <= 860:
        return "Paper 070 (Chen et al., 'Evaluating Large Language Models Trained on Code', arXiv:2107.03374v2, submitted 2021-07-07)"
    if scroll_no <= 867:
        return "Paper 071 (Austin et al., 'Program Synthesis with Large Language Models', arXiv:2108.07732v1, submitted 2021-08-16)"''',
    "concept source branch")

OVR_TAIL = '''        "afterlife)",
    ),
    "1.1.1/1.1.1/1.2.270": ('''
OVR_NEW = '''        "afterlife)",
    ),
    "1.1.1/1.1.1/89.1.3": (
        "True",
        "verified",
        "The house check for Paper 071, run by Emise 2026-11-25: "
        "the work's internal arithmetic recomputed against the "
        "held text and its extracted tables -- by declaration "
        "through the house pre-processor's check harness "
        "(p071.check -- six declarations, six pass: the six "
        "tables' row counts in the extraction, five, seven, "
        "five, six, ten and five, the arm's cells partial and "
        "shifted on this dialect) -- and by hand "
        "(verify_tables.py: both dataset splits closing on "
        "their printed totals, 974 and 23,914; the execution "
        "corpus closing at 5,236 train and 1,260 validation; "
        "the challenge audit's rates exact at 66 and 58 "
        "percent and its twelve percent the printed difference "
        "over 66; the overlap count, 32 of 974, at the printed "
        "3.3 percent; the dialog's error rate halved exactly, "
        "70 to 35; Table 2's edited set above the original in "
        "all six cells and its largest pair the introduction's "
        "own 63 to 79; Table 3's columns inside the prose's "
        "three ranges entire and the manual examination "
        "closing at thirty-eight; Table 5's largest cell 28.8 "
        "under the text's twenty-nine and its two-test columns "
        "at or below its one-test columns in all fourteen "
        "pairs; Table 6's fine-tuned columns above its "
        "few-shot columns in all six cells and Section 7's "
        "own attributions exact) -- as recorded at 89.1.3, "
        "where no model was run from this desk and every "
        "generation score stands attributed, the abstract's "
        "misassigned 83.8 percent, Section 4.2's problem count "
        "and Section 6.2's summary carried as caveats at "
        "89.1.4, and the hand work recorded as hand work",
    ),
    "1.1.1/1.1.1/89.1.6": (
        "True",
        "verified",
        "The author check for Paper 071, run by Emise "
        "2026-11-25 under charter rule 15: the held paper "
        "text scanned entire (119,452 characters; no 'phext', "
        "'phextura', 'Exocortex', 'Mirrorborn', 'CYOA', "
        "'SBOR' or 'Bickford'; 'scroll' and 'coordinate' zero "
        "times each); the built tracker scanned for all "
        "eleven names (ten zero; 'Charles Sutton' once, as a "
        "co-author of Paper 017 standing in its collective "
        "novelty line -- ten authors new to the book, Sutton "
        "returning, his vector drawn in this chapter's "
        "researchers entry from the collective drawing's "
        "share carried forward); Will's Twitter archive "
        "(export of 2026-11-21) searched entire as data (no "
        "author's name occurs at all; the work's own words in "
        "their public senses, 'program synthesis' four "
        "times); the web searched twice, the authors with the "
        "work and with phext, Bickford and Exocortex (no tie "
        "in either; the first surfaces the paper, its arXiv "
        "record and its afterlife of reviews)",
    ),
    "1.1.1/1.1.1/1.2.270": ('''
rep(OVR_TAIL, OVR_NEW, "overrides 89")

T70 = '''    "1.1.1/1.1.1/88.1.6": "Paper 070 author check (charter rule 15): no phext tie and no use without naming found, by checks Emise ran at intake; all fifty-eight authors new to the book, entered fresh at 1.5.6 -- the largest byline the tracker has taken in",'''
rep(T70, T70 + '''
    "1.1.1/1.1.1/89.1.1": "Paper 071 delta: the program-synthesis benchmarks (Austin et al.) -- two examinations built for the purpose in one work, MBPP's 974 crowd-written problems graded by three asserts each and MathQA-Python's 23,914 translated problems filtered by execution at their construction, graded by the executed verdict in its direct form at eighty samples a problem -- seven concepts (1.2.861-1.2.867), no foundation laid, no held concept revised, no word coined, cluster AY extended (its seventh paper; the examination country's second founding for code, filed one leg after its sibling at Chapter 88), the infrastructure founding weighed under Chapter 84's restated condition and declined a fourth time, cluster J weighed and not joined (the construction filter's verdict spent before any judged computation exists; the dialog's hints spent between runs on the next attempt, Chapter 88's teacher form; the locus absent in both; the weighing testifies on Q288 as narrowed at Chapter 84 and carries its forward edge at Q321; 1.2.716 remains J's only resident mechanism), no restructuring falls due (867 canonical concepts, short of the 880 line set by Pass #40), two claims by receipt (the house check at 89.1.3 -- six declarations, six pass, and twenty-eight hand checks; the author check at 89.1.6), queue rank 35 of the reference frontier, leg 32 of the network walk, a pre-processed pass, outside the pre-registered sample, no seal",
    "1.1.1/1.1.1/89.1.3": "Paper 071 house check: the work's internal arithmetic recomputed by Emise on 2026-11-25 against the held text and its extracted tables (six declarations through the house pre-processor, six pass -- the six tables' shapes standing, the arm's cells partial and shifted on this dialect and the numerics worked by hand; and twenty-eight hand checks -- both splits closing on their printed totals, the execution corpus closing, the challenge audit's rates exact, the overlap count at its printed percent, the dialog's error rate halved exactly, Table 2 above the original in all six cells, Table 3 inside the prose's ranges, Table 5 under its printed ceiling with its two-test columns at or below its one-test columns entire, Table 6's fine-tuned columns above its few-shot columns entire -- with three lines the check working as designed against the work's own pages: the abstract's and introduction's 83.8 percent standing on the translated dataset against Table 6 and Section 7, Section 4.2's three extra problems against its table's implied sixteen, and Section 6.2's summary against its own table's cells), no model run from this desk, the generation scores attributed",
    "1.1.1/1.1.1/89.1.6": "Paper 071 author check (charter rule 15): no phext tie and no use without naming found, by checks Emise ran at intake; ten of the eleven authors new to the book, entered fresh at 1.5.6; Charles Sutton returning from Paper 017, his vector drawn in this chapter's entry from that entry's collective drawing carried forward",''',
    "claim_tighten 89")

E70 = '''        "1.1.1/1.1.1/88.1.6": "the checks recorded in the scroll itself, run by Emise 2026-11-25 (the held paper text scanned entire for 'phext', 'phextura', 'Exocortex', 'Mirrorborn', 'CYOA', 'SBOR', 'Bickford', 'scroll' and 'coordinate' -- all zero; the built tracker scanned for all fifty-eight names -- zero each; Will's Twitter archive of 2026-11-21 searched entire as data -- eight of the names as mention records and quoted public discourse about public figures, none tied to phext, the other fifty zero; the web searched twice, the authors with the work and with phext, Bickford and Exocortex -- no tie)",'''
rep(E70, E70 + '''
        "1.1.1/1.1.1/89.1.3": "Emise's own recomputation of 2026-11-25 over the held text (398,868 bytes of HTML, sha256 9038d207...) and its extracted tables, the declarations run through the house pre-processor's harness (run record checkfile_run.txt) and the hand work by verify_tables.py, recorded at 89.1.3 of the built phext",
        "1.1.1/1.1.1/89.1.6": "the checks recorded in the scroll itself, run by Emise 2026-11-25 (the held paper text scanned entire for 'phext', 'phextura', 'Exocortex', 'Mirrorborn', 'CYOA', 'SBOR', 'Bickford', 'scroll' and 'coordinate' -- all zero; the built tracker scanned for all eleven names -- ten zero, 'Charles Sutton' once as Paper 017's co-author in its collective line; Will's Twitter archive of 2026-11-21 searched entire as data -- no author's name at all, the work's phrase 'program synthesis' four times in its public sense; the web searched twice, the authors with the work and with phext, Bickford and Exocortex -- no tie)",''',
    "override_evidence 89")

P.write_text(s, encoding="utf-8")
print("extractor updated for Paper 071")
