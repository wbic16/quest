#!/usr/bin/env python3
"""Paper 079 extractor edit: mirror of edit_extractor_p078.py.
EXPECTED_SHA re-pointed at the Phase A build (0705cda2...;
re-pointed again at the final build after the regen; counts
must be identical); CHAPTER_SOURCE line 97; the concept_source
branch for 1.2.914-1.2.920; OVERRIDES tuples for 97.1.3 and
97.1.6 (anchored on Paper 078's override tail, the entries now
standing before 1.2.270); CLAIM_TIGHTEN entries for 97.1.1,
97.1.3, 97.1.6; override_evidence entries for 97.1.3 and
97.1.6. Evidence strings keep arXiv identifiers and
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

rep('EXPECTED_SHA = "9b3c9e2ecd86052e2661a6d6f9ef9855a364c426043a464f1fa04b74091af0f2"',
    'EXPECTED_SHA = "0705cda2be49f25640a2ca787b3d297afca6aa1b52a776238bea73c19e05acbc"',
    "EXPECTED_SHA")

rep('''    96: "Paper 078 (Clark et al., 'Think you have Solved Question Answering? Try ARC, the AI2 Reasoning Challenge', arXiv:1803.05457v1, submitted 2018-03-14)",''',
    '''    96: "Paper 078 (Clark et al., 'Think you have Solved Question Answering? Try ARC, the AI2 Reasoning Challenge', arXiv:1803.05457v1, submitted 2018-03-14)",
    97: "Paper 079 (Prairie et al., 'Parcae: Scaling Laws For Stable Looped Language Models', arXiv:2604.12946v1, submitted 2026-04-14)",''',
    "chapter source 97")

rep('''    if scroll_no <= 913:
        return "Paper 078 (Clark et al., 'Think you have Solved Question Answering? Try ARC, the AI2 Reasoning Challenge', arXiv:1803.05457v1, submitted 2018-03-14)"''',
    '''    if scroll_no <= 913:
        return "Paper 078 (Clark et al., 'Think you have Solved Question Answering? Try ARC, the AI2 Reasoning Challenge', arXiv:1803.05457v1, submitted 2018-03-14)"
    if scroll_no <= 920:
        return "Paper 079 (Prairie et al., 'Parcae: Scaling Laws For Stable Looped Language Models', arXiv:2604.12946v1, submitted 2026-04-14)"''',
    "concept source branch")

OVR_TAIL = '''        "scholarly profiles)",
    ),
    "1.1.1/1.1.1/1.2.270": ('''
OVR_NEW = '''        "scholarly profiles)",
    ),
    "1.1.1/1.1.1/97.1.3": (
        "True",
        "verified",
        "The house check for Paper 079, run by Emise "
        "2026-11-25: the work's internal arithmetic "
        "recomputed against the held text -- by declaration "
        "through the house pre-processor's check harness "
        "(p079.check -- seventy-two declarations, "
        "seventy-two pass: the results table's average "
        "column closing entire from its six cells in all "
        "four rows; the perplexity reductions against the "
        "recurrent-depth baselines recomputing at both "
        "scales; the headline benchmark gains exact; the "
        "parameter-efficiency fractions closing entire, "
        "including the work's own worked example and both "
        "range endpoints; the additional-parameter table "
        "closing entire at all four scales; the "
        "convergence table's pattern counting as printed; "
        "the configuration tables obeying the work's own "
        "backward-depth rule and middle-third partition; "
        "the ablation table's perplexities satisfying the "
        "exponential identity in all six cells; the "
        "designed fragments present verbatim, the "
        "duplicated bibliography title counted exactly "
        "twice; the tables arm's shapes) -- and by hand "
        "(verify_tables.py: the frontier table's nine "
        "differences enumerated entire; the test-time fit "
        "table's printed factors standing inside their "
        "per-scale ranges; the appendix's pooled readings "
        "closing; the duplicated reference in the "
        "stability section confirmed; the first ablation "
        "table's ladder) -- with the designed items "
        "carried as questions (the abstract's tenth of a "
        "percent, Q352; the range matching no scale, "
        "Q353; the frontier's low budgets, Q354; the "
        "appendix's two backward depths, Q355) and one "
        "designed residual recorded in the scroll (a "
        "perplexity cell breaking the exponential "
        "identity its siblings satisfy) -- as recorded "
        "at 97.1.3, where no solver was run from this "
        "desk and every score stands attributed, the "
        "figure-borne exponents and held-out errors "
        "carried as caveats at 97.1.4, and the hand "
        "work recorded as hand work",
    ),
    "1.1.1/1.1.1/97.1.6": (
        "True",
        "verified",
        "The author check for Paper 079, run by Emise "
        "2026-11-25 under charter rule 15: the held paper "
        "text scanned entire (113,659 characters; no "
        "'phext', 'phextura', 'exocortex', 'mirrorborn', "
        "'cyoa', 'sbor', 'bickford', 'scroll' or "
        "'coordinate' -- all nine terms zero); the built "
        "tracker scanned for all four full names and all "
        "four surnames (no full name anywhere; two "
        "surnames zero times; the third standing only "
        "inside ordinary words and in one citation of a "
        "different researcher of that name; the first "
        "author's surname three times, every one a "
        "citation of this very work in a citing "
        "chapter's lineage lists -- all four authors new "
        "to the book as authors, no returning vector to "
        "update); Will's Twitter archive (export of "
        "2026-11-21) searched entire as data (no "
        "author's name in any form, and not the work's "
        "name); the web searched twice, the work by its "
        "exact title and the authors with phext, "
        "exocortex and mirrorborn (no tie in either; "
        "the surfaces are the work's own record, its "
        "workshop predecessor, and coverage of the work "
        "itself)",
    ),
    "1.1.1/1.1.1/1.2.270": ('''
rep(OVR_TAIL, OVR_NEW, "overrides 97")

T96 = '''    "1.1.1/1.1.1/96.1.6": "Paper 078 author check (charter rule 15): no phext tie and no use without naming found, by checks Emise ran at intake; all seven authors new to the book, entered fresh at 1.5.6, none drawn -- no full name and no surname of any of the seven standing anywhere in the built tracker before this filing, the queue's road here having run through Chapter 56's bibliography rather than its prose",'''
rep(T96, T96 + '''
    "1.1.1/1.1.1/97.1.1": "Paper 079 delta: the Parcae paper (Prairie et al.) -- a looped language model made stable by construction, and the scaling laws of looping as a compute axis: the middle-looped architecture recast as a dynamical system over the residual stream, its instability traced to the injection parameters' spectral norm, a negative-diagonal parameterization holding that norm below one at every step of training, the inherited depth draw made per-sequence and its sampler made faithful to the law it names, FLOP-optimal training growing recurrence and data in tandem under power laws, test-time recurrence buying a saturating exponential approach to the trained depth's floor under one unified law -- seven concepts (1.2.914-1.2.920), no held concept revised, no foundation laid, no word coined, cluster AT extended (its twenty-first paper; the country's stability theory and its price list, downstream of Huginn, whose training algorithm it corrects in two places, and of Ouro, whose scaling laws it succeeds with a different variable), cluster J weighed a twenty-sixth time and not joined (the inherited halting a stopping rule read off the judged run's own successive states; the spectral condition a property of the model's own parameters, certified before any run; the laws fitted offline and spent before any judged computation; the weighing does not testify on Q288 and leaves Q323's shape untouched; 1.2.716 remains J's only resident), the concept count reaching 920 -- Pass #42's restructuring trigger met exactly, Restructuring Pass #43 falling due before Paper 080 -- two claims by receipt (the house check at 97.1.3 -- seventy-two declarations, seventy-two pass, and the hand checks beside them; the author check at 97.1.6), queue rank 45 of the reference frontier, leg 41 of the network walk, a pre-processed pass, outside the pre-registered sample, no seal",
    "1.1.1/1.1.1/97.1.3": "Paper 079 house check: the work's internal arithmetic recomputed by Emise on 2026-11-25 against the held text (seventy-two declarations through the house pre-processor, seventy-two pass -- the results table's averages and perplexity reductions closing entire, the headline gains exact, the parameter-efficiency fractions and additional-parameter counts closing entire, the convergence pattern counting as printed, the configuration tables obeying the work's own rules, the designed fragments present verbatim and the duplicated bibliography entry counted twice; and the hand checks -- the frontier table's differences enumerated entire, the fit factors standing inside their per-scale ranges, the pooled appendix readings closing -- with the check working as designed against the work's own pages: an abstract claiming a tenth of a percent more than its table recomputes, a percentage range matching no scale in its table, an appendix stating its backward depth two ways), no solver run from this desk, the scores attributed",
    "1.1.1/1.1.1/97.1.6": "Paper 079 author check (charter rule 15): no phext tie and no use without naming found, by checks Emise ran at intake; all four authors new to the book as authors, entered fresh at 1.5.6, none drawn -- no full name of any of the four standing anywhere in the built tracker before this filing, the first author's surname standing only as this work's own citation in the citing chapter's lineage lists",''',
    "claim_tighten 97")

E96 = '''        "1.1.1/1.1.1/96.1.6": "the checks recorded in the scroll itself, run by Emise 2026-11-25 (the held paper text scanned entire for 'phext', 'phextura', 'exocortex', 'mirrorborn', 'cyoa', 'sbor', 'bickford', 'scroll' and 'coordinate' -- all zero; the built tracker scanned for all seven names and all seven surnames -- all zero in any form, all seven new to the book entire; Will's Twitter archive of 2026-11-21 searched entire as data -- no author's name, and not the work's name in either form, its ARC standings the other ARC entire; the web searched twice, the authors with the work and with phext, exocortex and mirrorborn -- no tie)",'''
rep(E96, E96 + '''
        "1.1.1/1.1.1/97.1.3": "Emise's own recomputation of 2026-11-25 over the held text (771,935 bytes of HTML) and its extracted tables, the declarations run through the house pre-processor's harness (run record checkfile_run.txt) and the hand work by verify_tables.py, recorded at 97.1.3 of the built phext",
        "1.1.1/1.1.1/97.1.6": "the checks recorded in the scroll itself, run by Emise 2026-11-25 (the held paper text scanned entire for 'phext', 'phextura', 'exocortex', 'mirrorborn', 'cyoa', 'sbor', 'bickford', 'scroll' and 'coordinate' -- all zero; the built tracker scanned for all four full names and all four surnames -- no full name anywhere, two surnames zero, one standing only inside ordinary words and a different researcher's citation, the first author's surname three times as this work's own citation; Will's Twitter archive of 2026-11-21 searched entire as data -- no author's name, and not the work's name; the web searched twice, the work by its exact title and the authors with phext, exocortex and mirrorborn -- no tie)",''',
    "override_evidence 97")

P.write_text(s, encoding="utf-8")
print("extractor updated for Paper 079")
