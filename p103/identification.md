# Leg 65 — identification sweep of ranks 71–73, the Casselman name-nodes (EE 778, 2026-11-25)

Bookkeeping and identification only: no paper filed, research.phext
untouched (sha256
115d231971b8ab061b0bace726416e24e6388dbad2102c1b1772946cb619a911
before and after — the state Paper 100's filing left). Queue: 624
lines before and after; only the three records under resolution
changed. Identification rested on held records only — zero external
fetches. Precedents: p079/identification.md (leg 40),
p079/name-node-sweep.md (ranks 43–46), p080/mention-sweep-48-50.md
and leg 43's marking (rank 50, non-work), p087/identification.md
(leg 49).

## The band and its mechanics

Ranks 71–73 are three consecutive name-nodes, all cited_by_chapters
[54]: `n:casselman` (authors "Casselman"), `n:casselman+jacquet`
("Casselman & Jacquet"), `n:casselman+wallach` ("Casselman &
Wallach"); title, year, arXiv ID all null. graph.json carries each
with sources ["name-mention"], count 1, in_corpus_chapter null.

The minting instrument is stage3b_tier3.py, read entire: it scans
the tracker's filed chapter scrolls (and the source index's
per-paper entries) for surname shapes — hyphenated pairs standing
before a context word (functor / module / representations /
theorem / conjecture / …), "X and Y" pairs, possessives "X's",
"X et al.", "the X" + context word — excluding each chapter's own
authors (Chapter 54's are Xiao & Yu). tier3.json's chapter-54
entries for these surnames are exactly: ("casselman") via
chapter-text, ("casselman") via source-index,
("casselman","jacquet") via chapter-text, ("casselman","wallach")
via chapter-text. Re-running the script's own patterns over
Chapter 54's scrolls as they now stand reproduces the generating
instances, quoted per rank below.

The distinguishing test is leg 43's, from the rank-50 record: the
duplicate class requires a filed work the name denotes (as "Ouro"
denoted rank 19's bibliography entry); where the name denotes no
work at all, the closure is non-work, the substance it carries
standing inside the filings.

## Rank 71 — n:casselman — NON-WORK (marked this leg)

Sources read: queue record; graph.json node; tier3.json (both
chapter-54 routes); stage3b_tier3.py; Chapter 54's filed scrolls
(the pattern re-run above); Paper 036's held text
(p036/paper036.txt, 42 Casselman occurrences, read entire);
mentions.json; bib_edges.jsonl (chapter 54 searched entire; all
chapters for the pair test under ranks 72–73); queue.jsonl
searched entire for Casselman records.

Generating instances: every chapter-text instance of the single
surname is the possessive — "Casselman's comparison conjecture"
(the source-index entry for Paper 036, "# Paper 036 — A proof of
Casselman's comparison conjecture (Xiao & Yu)"; the chapter's
novelty scroll, "1.2.495 Casselman's comparison theorem"). No
"Casselman et al.", no "the Casselman" instance stands. The
possessive names a theorem and its conjecture, not a work: the
comparison theorem stands filed as concept 1.2.495 in Chapter 54
itself, and the citing paper's own text classes its Casselman
results as folklore — "Theorem 1.1 and Corollary 1.2 are folklore
theorems of Casselman" (paper036.txt line 281) — with
"Corollaries 1.3, 1.4, 1.5" learned "from Casselman during email
communication in January 2021" (lines 281–282). The text's one
further bare-surname theorem mention, "Casselman's embedding
theorem" (line 1146), carries no citation and attaches on held
records to no distinct work; the book's scrolls spend it as a
tool inside filed chapters (Chapter 54's Theorem 5.1 proof;
Paper 100's Step 1).

Every Casselman-authored work Chapter 54's bibliography carries
reached the queue by the bibliography route, as its own record,
and stands filed: [Cas89] "Canonical extensions of
Harish-Chandra modules to representations of G", Canad. J. Math.
41 (1989) — rank 63, Paper 093; [CHM00] Casselman, Hecht &
Milicic, "Bruhat filtrations and Whittaker vectors for real
groups" (2000) — rank 59, Paper 089; [CO78] Casselman & Osborne,
"The restriction of admissible representations to n" (1978) —
rank 68, Paper 098. mentions.json's only chapter-54 Casselman
entry (surnames ["Casselman"], year 1989) is that same filed
1989 paper. No Casselman work the bare surname can denote in
this chapter stands unfiled, and the node itself denotes none
of them — its mentions are the possessive residue above.

Kept apart, on the record: two Casselman works stand in the
wider held field but are not this node's denotation, which is
Chapter 54's mentions entire — [Ca78], Casselman's ICM Jacquet
modules (1978), standing in Paper 082's bibliography and
frontier pool (its references scroll checks it against rank 68
and sets it aside: "NOT rank 68 — that is the Casselman-Osborne
paper of the same year"); and Casselman & Osborne's 1975
n-cohomology companion (Compositio Math. 31), excluded at Paper
098's identification as a work distinct from [CO78]. Neither
stands in Chapter 54's record; neither is a bare-surname
denotation. Their turns, if any, come through the frontier
mechanism, not this node.

Disposition: NON-WORK, in leg 43's form. The node names the
person behind the chapter's eponyms; the substance it carries
stands filed — the comparison theorem at 1.2.495, the
conjecture's career at Chapters 108 (the unpublished theorem's
proof state, 1.2.1016), 111 and 118 (Theorem 1.5's testimony;
Q180 stands open in general).

## Rank 72 — n:casselman+jacquet — NON-WORK (marked this leg)

Sources read: queue record; graph.json node; tier3.json;
stage3b_tier3.py; Chapter 54's filed scrolls (pattern re-run);
Paper 036's held text; bib_edges.jsonl searched entire (all
chapters); queue.jsonl searched entire; research.phext
searched entire.

Generating instances: the hyphenated pair before a context
word — "its Casselman-Jacquet completion E = CJ_U(V)
(1.2.507)" and "1.2.507 the Casselman-Jacquet functor — the
instrument rule". The pair names the functor: concept 1.2.507,
"Casselman-Jacquet functor — algebraic CJ_U and smooth
CJ_U^infinity — the completion functors at the proof's centre",
filed in Chapter 54 itself. Paper 036's text agrees: "the
Casselman-Jacquet functor and the smooth Casselman-Jacquet
functor" (line 233), "comparison through Casselman-Jacquet
modules" (line 162), keywords "Casselman-Jacquet module"
(line 89).

No work co-authored by Casselman & Jacquet is cited in any held
record. Chapter 54's bibliography (bib_edges, searched entire)
carries Casselman only as [Cas89] solo, [CHM00], and [CO78];
across every extracted chapter, bib_edges carries zero
Casselman-Jacquet-authored edges (the only Jacquet-authored
edge besides a title adjective is [JL], Jacquet & Langlands,
chapter 51 — rank 1's work, a different pair). In research.phext
the pair stands 96 times, every standing the functor's adjective
name; the functor's career runs through filed chapters (Paper
082, the smooth functor's stability; Paper 100, its
transitivity at 1.2.1097). The queue holds no other
Casselman-Jacquet record.

Disposition: NON-WORK, in leg 43's form — an eponym pair naming
an object, exactly the Elo shape: no denoted work; the
substance (the functor, 1.2.507) already stands inside the
citing chapter's own filing.

## Rank 73 — n:casselman+wallach — NON-WORK (marked this leg)

Sources read: queue record; graph.json node; tier3.json;
stage3b_tier3.py; Chapter 54's filed scrolls (pattern re-run);
Paper 036's held text; bib_edges.jsonl searched entire (all
chapters); research.phext searched entire.

Generating instances: the hyphenated pair before the context
word "representations" — "pi ranges over Casselman-Wallach
representations (1.2.496)". The pair names the representation
class: concept 1.2.496, "the Casselman-Wallach representation —
a smooth Frechet representation of moderate growth whose
K-finite vectors form a Harish-Chandra module and which is the
Casselman-Wallach globalization of that module", filed in
Chapter 54 itself. Paper 036's text agrees throughout (42
Casselman occurrences; the class at lines 77, 133, 145, 185,
214, and the globalization theorem at line 136: "guaranteed by
the Casselman-Wallach globalization theorem [Cas89] and
[Wal92, Chapter 11]").

No work co-authored by Casselman & Wallach is cited in any held
record. Chapter 54's bibliography carries no such entry;
bib_edges across all extracted chapters carries zero
Casselman-Wallach-authored edges; the pair's one further
bibliography standing is inside a title — Xue, "Casselman-
Wallach globalizations via tensor products" [Xue26], Xue sole
author, the pair naming the construction, not a byline. The
book's own prose is explicit that the shared name rests on two
separate works: the smooth globalization stands in the filed
scrolls as "defined and studied by Casselman and Wallach
(references [2] and [8])" (Paper 090's frame, 1.2.1009's
neighbourhood), and Chapter 54's text keys the theorem to
[Cas89] and [Wal92] separately — Casselman 1989, filed via
rank 63 as Paper 093, and Wallach's Real Reductive Groups II
(1992), filed via rank 61 as Paper 091. In research.phext the
pair stands 149 times (plus 3 en-dash), every standing the
class's or the globalization's adjective name.

Disposition: NON-WORK, in leg 43's form — an eponym pair naming
a class and a construction; no denoted work; the substance
stands filed at 1.2.496 and in the two separately-filed source
works.

## Markings (in place, EE 778)

All three records: status "non-work", identified_ee 778,
identified_date 2026-11-25, note naming the evidence and this
record — in the standing form of rank 50's marking. Title,
authors, year, arXiv ID left as extracted (nulls stand: the
records never carried a work's fields). No duplicate_of_rank:
the duplicate class requires a denoted filed work, and each
node denotes none. Tasks note appended to
26.7.9/9.12.20/17.6.9; tasks.phext rebuilt CURRENT. No TLUF,
phextura, or mastery legs — no tracker change.

## Tally

- Ranks swept: 71, 72, 73 (the whole consecutive Casselman
  name-node run). The name-node band itself continues — rank
  74 (n:chandra) and rank 75 (n:ext+tor) stand queued for
  their own legs, outside this sweep's scope.
- Non-work closures: 71, 72, 73 — three queue ranks that carried
  no paper, closed without inflating the paper count. Walk
  ranks resolved now 73/624 (60 filed + 4 duplicates + 4
  non-work [50, 71, 72, 73] + 1 deferred-no-public-text + 4
  deferred-no-source), by the queue's own census.
- Duplicates: none. Resolves unfiled: none — the sweep did not
  stop; no filing leg arises from this band.
- Fetches: 0. research.phext untouched; queue 624 lines
  preserved.
