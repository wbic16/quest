# Leg 66 — identification sweep of ranks 74–75, the tail of Chapter 54's name-node band (EE 778, 2026-11-25)

Bookkeeping and identification only: no paper filed, research.phext
untouched (sha256
115d231971b8ab061b0bace726416e24e6388dbad2102c1b1772946cb619a911
before and after — the state Paper 100's filing left). Queue: 624
lines before and after; only the two records under resolution
changed. Identification rested on held records only — zero external
fetches. Precedents: p103/identification.md (leg 65),
p079/identification.md (leg 40), p079/name-node-sweep.md (ranks
43–46), p080/mention-sweep-48-50.md and leg 43's marking (rank 50,
non-work), p087/identification.md (leg 49).

## The band's tail and its mechanics

Ranks 74–75 are the last two name-nodes minted from Chapter 54:
`n:chandra` (authors "Chandra") and `n:ext+tor` (authors "Ext &
Tor"); title, year, arXiv ID all null; cited_by_chapters [54].
graph.json carries each with sources ["name-mention"], count 1,
in_corpus_chapter null — the same shape as ranks 71–73.

The minting instrument is stage3b_tier3.py, read entire (its
mechanics are stated in leg 65's record). tier3.json's chapter-54
entries in this neighbourhood are exactly three: ("chandra"),
("ext", "tor"), and ("harish-chandra"), all via chapter-text.
Re-running the script's own patterns over Chapter 54's scrolls as
they now stand in the live phext (9 scrolls) reproduces each
node's generating instances, quoted per rank below.

The distinguishing test is leg 43's, from the rank-50 record: the
duplicate class requires a filed work the name denotes; where the
name denotes no work at all, the closure is non-work, the
substance it carries standing inside the filings.

## Rank 74 — n:chandra — NON-WORK (marked this leg)

Sources read: queue record; graph.json node; tier3.json;
stage3b_tier3.py; Chapter 54's filed scrolls (the pattern re-run
above); bib_edges.jsonl (chapter 54 searched entire; all chapters
for author fields); mentions.json searched entire;
queue.jsonl searched entire for Chandra records; the concept and
foundation scrolls 1.2.499, 1.3.356; rank 2's queue record.

Generating instances: the single-surname pattern SINGLE_THE —
"the Harish-Chandra module" — matched twice in the scrolls as
they now stand ("1.2.499 the Harish-Chandra module pi_K"; "the
Harish-Chandra module (1.3.356)"). The pattern takes the matched
surname whole and then splits it on the hyphen, keeping the tail:
group(1) is "Harish-Chandra", and split('-')[-1] yields "Chandra".
The node is a fragment of a hyphenated name, minted by the split.
The hyphen-pair route over the same scrolls separately yields
("harish-chandra") via the script's SINGLE_NAMES exception —
that route feeds rank 2, below.

What the name denotes in the chapter's record: "Chandra" never
stands bare in Chapter 54's scrolls (0 bare standings; all 3
standings are "Harish-Chandra module"). The full name is
Harish-Chandra's, and what it names here is the module concept:
concept 1.2.499, "the Harish-Chandra module pi_K — the object of
Paper 036", and foundation 1.3.356, "the Harish-Chandra module.
A (g, K)-module…" — both filed, the concept in Chapter 54 itself.
Chapter 54's bibliography (20 bib edges, searched entire)
carries no Harish-Chandra-authored work: the name stands inside
other men's titles — Casselman's "Canonical extensions of
Harish-Chandra modules…" [Cas89], Hecht & Schmid's "…
n-homology of Harish-Chandra modules", and the proceedings
volume "The Mathematical Legacy of Harish-Chandra" carrying
[CHM00] — each work filed under its own bibliography-route
record (ranks 63, 65, 59). mentions.json holds no chapter-54
Chandra entry. (The one other Chandra in the held field is a
different person entire: Chandra Bhagavatula, co-author of
WinoGrande, filed at rank 39 — a first name, not this node.)

Relation to rank 2, kept distinct on the record: rank 2 is
`n:harish-chandra` (cited_by_chapters [42, 54]), standing
deferred-no-source with its reason stated — "a name-node (the
Harish-Chandra oeuvre as named in ch42/ch54), not one specific
work; nothing single to fetch." Rank 74 is not a duplicate of
rank 2: rank 2 is not a filed work, and the duplicate class
requires a denoted filed work. The two records are the same
man's name taken by two different pattern routes — the whole
name held at rank 2 in its deferred form, its tail fragment
minted again from chapter 54 alone at rank 74. This leg closes
only the fragment; rank 2's standing and its stated reason are
untouched, and the oeuvre question remains exactly where rank 2
holds it.

Disposition: NON-WORK, in leg 43's form. The node names a person
through his eponym; it denotes no work; the substance it carries
— the Harish-Chandra module — stands filed at 1.2.499 and
1.3.356.

## Rank 75 — n:ext+tor — NON-WORK (marked this leg)

Sources read: queue record; graph.json node; tier3.json;
stage3b_tier3.py; Chapter 54's filed scrolls (the pattern re-run
above); bib_edges.jsonl (chapter 54 searched entire);
queue.jsonl searched entire; foundation scroll 1.3.358.

Generating instance: the pair pattern PAIR_AND — "Tor and Ext"
— matched once, in the chapter's foundations sentence:
"Foundations and words held standing, cited where they stand:
the Harish-Chandra module (1.3.356), the universal enveloping
algebra and its augmentation ideal (1.3.357), Tor and Ext
(1.3.358), and a Frechet space with strict exactness (1.3.359),
laid down by this chapter". The pattern's lookahead is satisfied
by the " (" of the coordinate that follows. The queue key sorts
the pair as ext+tor; the scrolls' own order is "Tor and Ext".

What the pair denotes: the derived functors themselves —
foundation 1.3.358, "Tor and Ext — the derived functors of tensor
and Hom. For modules over a ring, Tor_i(M, N) measures the
failure of tensoring with M to be exact…; Ext^i(M, N)…", laid
down by Chapter 54 itself. Ext and Tor each stand 9 times in the
chapter's scrolls, every standing the functor. They are
mathematical objects, not persons: no work authored by "Ext &
Tor" is cited in any held record (chapter 54's bibliography
searched entire; no such bib edge in any chapter), and none
could stand in a byline — the queue's authors field "Ext & Tor"
is the extractor's surname-pair shape fitted over two functor
names joined by "and".

Disposition: NON-WORK, in leg 43's form — one step past leg 65's
eponym pairs: not a person's name at all, but the objects
themselves, whose substance stands filed at 1.3.358 in the
citing chapter's own foundations.

## Markings (in place, EE 778)

Both records: status "non-work", identified_ee 778,
identified_date 2026-11-25, note naming the evidence and this
record — in the standing form of rank 50's and ranks 71–73's
markings. Title, authors, year, arXiv ID left as extracted
(nulls stand: the records never carried a work's fields). No
duplicate_of_rank: the duplicate class requires a denoted filed
work, and each node denotes none. Tasks note appended to
26.7.9/9.12.20/17.6.9; tasks.phext rebuilt CURRENT. No TLUF,
phextura, or mastery legs — no tracker change.

## Tally

- Ranks swept: 74, 75 — the whole remaining Chapter 54
  name-node band; with leg 65's 71–73, the band is closed.
  The queue's next band is Chapter 53's mention band (rank 76,
  `m:pu||2025`, and its neighbours), outside this sweep's scope.
- Non-work closures: 74, 75 — two queue ranks that carried no
  paper, closed without inflating the paper count. Walk ranks
  resolved now 75/624 (60 filed + 4 duplicates + 6 non-work
  [50, 71, 72, 73, 74, 75] + 1 deferred-no-public-text + 4
  deferred-no-source), by the queue's own census.
- Duplicates: none. Resolves unfiled: none — the sweep did not
  stop; no filing leg arises from this band.
- Fetches: 0. research.phext untouched; queue 624 lines
  preserved.
