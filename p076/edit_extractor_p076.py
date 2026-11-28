#!/usr/bin/env python3
"""Paper 076 extractor edit (recovery pass): mirror of
edit_extractor_p075.py, written against the extractor's actual
forms (verified first-hand this pass): EXPECTED_SHA re-pointed
at the Phase A build (the live phext, sha 96b7c3c4...; re-pointed
again at the final build after the regen; counts must be
identical); CHAPTER_SOURCE line 94; the concept_source branch
for 1.2.896-1.2.901; OVERRIDES tuples for 94.1.3 and 94.1.6
(anchored on Paper 075's override tail, the entry now standing
before 1.2.270); CLAIM_TIGHTEN entries for 94.1.1, 94.1.3,
94.1.6; override_evidence entries for 94.1.3 and 94.1.6.
Evidence strings keep arXiv identifiers and version-shaped
tokens out (the phextura converter reads version-shaped tokens
as coordinates). Every anchor count-asserted unique before
replacing. The override evidence is drawn from the LIVE
Chapter 94 scrolls, audited this pass against the original
pass's independent record."""
import pathlib, sys
P = pathlib.Path("/home/hatch/workspace/research-tracker/epistemic/extract_registry.py")
s = P.read_text(encoding="utf-8")
def rep(old, new, name):
    global s
    n = s.count(old)
    if n != 1:
        print(f"FAIL {name}: {n} occurrences"); sys.exit(1)
    s = s.replace(old, new, 1); print("ok", name)

rep('EXPECTED_SHA = "0ec7658d827c06238d1488a42e76e8256bb096f65b2bf16d399468473ca84125"',
    'EXPECTED_SHA = "96b7c3c4b9d89464b9bcc7fc60431acff940ba490bfc37d1053fed5204865a17"',
    "EXPECTED_SHA")

rep('''    93: "Paper 075 (Sakaguchi et al., 'WinoGrande: An Adversarial Winograd Schema Challenge at Scale', arXiv:1907.10641v2, submitted 2019-07-24)",''',
    '''    93: "Paper 075 (Sakaguchi et al., 'WinoGrande: An Adversarial Winograd Schema Challenge at Scale', arXiv:1907.10641v2, submitted 2019-07-24)",
    94: "Paper 076 (Dehghani et al., 'Universal Transformers', arXiv:1807.03819v3, submitted 2018-07-10)",''',
    "chapter source 94")

rep('''    if scroll_no <= 895:
        return "Paper 075 (Sakaguchi et al., 'WinoGrande: An Adversarial Winograd Schema Challenge at Scale', arXiv:1907.10641v2, submitted 2019-07-24)"''',
    '''    if scroll_no <= 895:
        return "Paper 075 (Sakaguchi et al., 'WinoGrande: An Adversarial Winograd Schema Challenge at Scale', arXiv:1907.10641v2, submitted 2019-07-24)"
    if scroll_no <= 901:
        return "Paper 076 (Dehghani et al., 'Universal Transformers', arXiv:1807.03819v3, submitted 2018-07-10)"''',
    "concept source branch")

OVR_TAIL = '''        "immunologist)",
    ),
    "1.1.1/1.1.1/1.2.270": ('''
OVR_NEW = '''        "immunologist)",
    ),
    "1.1.1/1.1.1/94.1.3": (
        "True",
        "verified",
        "The house check for Paper 076, run by Emise "
        "2026-11-25: the work's internal arithmetic "
        "recomputed against the held text -- by declaration "
        "through the house pre-processor's check harness "
        "(p076.check -- forty-four declarations, "
        "forty-four pass: the agreement table's kept cells "
        "and row counts; the appendix best-seed table's "
        "twenty task rows and its printed averages; the "
        "translation gaps at 0.9 and 0.5; the seed-average "
        "sums and their means; fifteen load-bearing "
        "sentences present) -- and by hand "
        "(verify_tables.py: seventeen checks, seventeen "
        "pass -- the first table's halting row read against "
        "the held text where the tables arm dropped it, "
        "the appendix's failed counts at 0, 0, 3 and 5 "
        "against both printed rows, the agreement table's "
        "five exact deltas and its two rows tying the best "
        "previous total, the language-understanding table's "
        "halting score standing above the previous best its "
        "table prints, the algorithmic and "
        "learning-to-execute tables' cells read against "
        "the held text where the extraction dropped them, "
        "the translation table's ordering and its headline "
        "configuration, the ponder means rising with the "
        "supporting facts) -- with one designed tension "
        "(the agreement table's one-attractor delta printed "
        "as -0.008 against the derived -0.010) and one "
        "designed negative (the learning-to-execute "
        "section's summary sentence sending its two tables "
        "to their tasks the wrong way round against their "
        "captions) -- as recorded at 94.1.3, where no model "
        "was run from this desk and every score stands "
        "attributed, the translation headline's different "
        "configuration, the best-of-ten-runs selection "
        "behind the headline rows and the universality "
        "sketch's stated assumptions carried as caveats at "
        "94.1.4, and the hand work recorded as hand work",
    ),
    "1.1.1/1.1.1/94.1.6": (
        "True",
        "verified",
        "The author check for Paper 076, run by Emise "
        "2026-11-25 under charter rule 15: the held paper "
        "text scanned entire (61,977 characters; no "
        "'phext', 'phextura', 'exocortex', 'mirrorborn', "
        "'cyoa', 'sbor' or 'bickford'; 'scroll' zero times; "
        "'coordinate' once, in the work's own phrase "
        "'coordinate embeddings'); the built tracker "
        "scanned for all five names (Gouws, Vinyals and "
        "Uszkoreit zero times in any form; Dehghani nine "
        "times, every standing a citation of this work as "
        "the lineage head, never as an author of an "
        "ingested work; Kaiser twelve times by surname, "
        "eight of them in full, every standing Papers "
        "070's and 072's filings entire, the one returning "
        "as those works' co-author); Will's Twitter "
        "archive (export of 2026-11-21) searched entire as "
        "data (no author's full name, and not the work's "
        "name in either case; the surname 'Kaiser' six "
        "times, all other men); the web searched twice, "
        "the authors with the work and with phext, "
        "exocortex and mirrorborn (no tie in either; the "
        "first surfaces the paper, its arXiv record, its "
        "conference proceedings form, its review page and "
        "a patent naming the five as inventors)",
    ),
    "1.1.1/1.1.1/1.2.270": ('''
rep(OVR_TAIL, OVR_NEW, "overrides 94")

T93 = '''    "1.1.1/1.1.1/93.1.6": "Paper 075 author check (charter rule 15): no phext tie and no use without naming found, by checks Emise ran at intake; two authors new to the book, entered fresh at 1.5.6; two returning from Paper 074, their vectors drawn in this chapter's entry from their Paper 074 balances carried forward on the standing basis",'''
rep(T93, T93 + '''
    "1.1.1/1.1.1/94.1.1": "Paper 076 delta: the Universal Transformers paper (Dehghani et al.) -- the Transformer made recurrent over depth instead of over positions: one block, self-attention and transition together, its weights tied across every step, revising all positions' representations in parallel -- six concepts (1.2.896-1.2.901), one held concept revised (1.2.523, the looped Transformer, the lineage head it has named since Paper 038 now filed in its own right and the scroll revised to stand on its source, the founding form entered from the work itself: both the attention weights and the transition weights tied across steps), no foundation laid, no word coined, cluster AT extended (its twentieth paper; the cluster's founding ancestor arriving after its descendants, as contrastive decoding's founding arrived at Chapter 85 and the HumanEval table's at Chapter 88), cluster J weighed a twenty-third time and not joined (the halting mechanism decides inside the run whether each position's computation continues, but consults no reference distinct from the judged object -- the halting probability read off the run's own state, the decision spent on the run's length and not on its content; a stopping rule, kin to the oracle step count and the convergence exit, on the steering side of the line drawn at 77.2.2; the weighing testifies on Q288 as narrowed at Chapter 84 and leaves Q323's shape untouched; 1.2.716 remains J's only resident), a restructuring falls due (901 canonical concepts, across the 900 line Pass #41 set; the restructure runs as its own pass before Paper 077), two claims by receipt (the house check at 94.1.3 -- forty-four declarations, forty-four pass, and seventeen hand checks, one a designed tension and one a designed negative; the author check at 94.1.6), queue rank 40 of the reference frontier, leg 37 of the network walk, a pre-processed pass, outside the pre-registered sample, no seal",
    "1.1.1/1.1.1/94.1.3": "Paper 076 house check: the work's internal arithmetic recomputed by Emise on 2026-11-25 against the held text (forty-four declarations through the house pre-processor, forty-four pass -- the tables' row counts and kept cells, the appendix best-seed table's row sums and printed averages, the translation gaps, the seed-average sums and means, fifteen load-bearing sentences present; and seventeen hand checks -- the results tables read cell-for-cell where the extraction kept them and against the held text where it dropped cells entire, the failed counts, the agreement table's deltas and totals, the headline configuration, the ponder ordering -- with two lines the check working as designed against the work's own pages: the agreement table's one-attractor delta printed as -0.008 against the derived -0.010, and the learning-to-execute summary sentence's 'respectively' inverted against its tables' captions), no model run from this desk, the scores attributed",
    "1.1.1/1.1.1/94.1.6": "Paper 076 author check (charter rule 15): no phext tie and no use without naming found, by checks Emise ran at intake; four authors new to the book, entered fresh at 1.5.6; one returning from Papers 070 and 072, his vector drawn in this chapter's researchers entry from his Paper 072 balance carried forward on the standing basis",''',
    "claim_tighten 94")

E93 = '''        "1.1.1/1.1.1/93.1.6": "the checks recorded in the scroll itself, run by Emise 2026-11-25 (the held paper text scanned entire for 'phext', 'phextura', 'exocortex', 'mirrorborn', 'cyoa', 'sbor', 'bickford', 'scroll' and 'coordinate' -- all zero; the built tracker scanned for all four names -- two zero, two standing only as Paper 074's filing entire, the two returning as its co-authors; Will's Twitter archive of 2026-11-21 searched entire as data -- no author's name, and not the work's name or its field phrases; the web searched twice, the authors with the work and with phext, exocortex and mirrorborn -- no tie)",'''
rep(E93, E93 + '''
        "1.1.1/1.1.1/94.1.3": "Emise's own recomputation of 2026-11-25 over the held text (308,404 bytes of HTML) and its extracted tables, the declarations run through the house pre-processor's harness (run record checkfile_run.txt) and the hand work by verify_tables.py, recorded at 94.1.3 of the built phext",
        "1.1.1/1.1.1/94.1.6": "the checks recorded in the scroll itself, run by Emise 2026-11-25 (the held paper text scanned entire for 'phext', 'phextura', 'exocortex', 'mirrorborn', 'cyoa', 'sbor', 'bickford' and 'scroll' -- all zero, 'coordinate' once in the work's own phrase; the built tracker scanned for all five names -- three zero, one standing only as this work's citations, one standing only as Papers 070's and 072's filings entire, the one returning as their co-author; Will's Twitter archive of 2026-11-21 searched entire as data -- no author's name, and not the work's name; the web searched twice, the authors with the work and with phext, exocortex and mirrorborn -- no tie)",''',
    "override_evidence 94")

P.write_text(s, encoding="utf-8")
print("extractor updated for Paper 076")
