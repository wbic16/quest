# Leg 67 — rank 76 identification: the Pu (2025) mention resolves unfiled (EE 778, 2026-11-25)

Identification only: no paper filed, no queue marking made (the
resolves-unfiled form leaves the rank queued for its own filing
leg), research.phext untouched (sha256
115d231971b8ab061b0bace726416e24e6388dbad2102c1b1772946cb619a911
before and after — the state Paper 100's filing left). Queue: 624
lines before and after, rank 76's record byte-identical.
Identification rested on held records for the mention's contexts
and uniqueness, plus ONE external fetch — the citing paper's own
arXiv HTML — for the bibliography entry the held records never
carried (Chapter 53's bibliography stands in no bib_edges: the
extraction covers chapters 42–45, 51, 54, 56 only). Precedents:
p087/identification.md (leg 49), p103/p104 (legs 65/66).

## The record under resolution

Queue rank 76, key `m:pu||2025` — a mention ("m:") record: title
null, authors "Pu et al.", year 2025, arxiv_id null,
cited_by_chapters [53], status queued. graph.json carries it
with sources ["mention"], count 1, in_corpus_chapter null.
Chapter 53 is Paper 035: Le Chen & Fei Pu, "Gumbel Fluctuations
of the Maximum of the Airy_1 Process", arXiv:2611.23658
(chapter_records.json).

## The mention's contexts (held records entire)

- mentions.json holds exactly one chapter-53 Pu entry:
  {"chapter": 53, "surnames": ["Pu"], "year": 2025} (index 48).
  Its arxiv_mentions section (15 entries) holds no Pu entry.
- Chapter 53's author-check scroll (53.1.6, p035/texts/
  ch53_16.txt), listing the paper's eighteen references read
  entire: "Sasamoto (2005); Quastel and Remenik; Pu (2025);
  Ferrari and Liu (2024); Chen and Pu (2026) among them"; and in
  its prior-art leg: "the first-order law from Pu".
- Chapter 53's results scroll (53.1.4, ch53_14.txt): "a
  first-order law that was already known — M_N/(log N)^{2/3} ->
  gamma almost surely (Pu), with the almost-sure extrema laws of
  Basu and Bhattacharjee beside it".
- Chapter 53's formal-core scroll (53.1.2, ch53_12.txt):
  Proposition 4.3 priced "on the association of A_1 (Pu) and
  the covariance law of Basu, Busani and Ferrari".
- p035/distillation.md: "Prior first-order law: Pu [15] —
  M_N/(log N)^{2/3} -> gamma a.s.; Basu & Bhattacharjee [2] a.s.
  extrema laws. This paper is the fluctuation law."

So the mention denotes Paper 035's reference [15], spent at two
points: the almost-sure first-order law of the maximum, and the
association of the Airy_1 process. The held records carry no
title, no byline beyond the surname, and no bibliography entry
for it — the gap the one fetch closed.

## The fetch (one, held and reused)

Fetched once, single-threaded: the citing paper's arXiv HTML,
https://arxiv.org/html/2611.23658v1 (crawled 2026-11-26 00:44
UTC = 2026-11-25 18:44 CST). It established:

- The citing sentences, verbatim: §1.1 — "Pu [15] proved that,
  almost surely, M_N/(log N)^{2/3} converges to (1/2)(3/2)^{2/3}.
  Basu and Bhattacharjee [2] obtained almost-sure laws for the
  extrema of both Airy processes." §1.4 — "we discretize each
  unit interval and use the association of Airy1 proved by
  Pu [15], together with Newman's inequality [11]." Both spends
  are the two the held scrolls record.
- The bibliography entry entire: "[15] Pu, F.: Ergodicity, CLT
  and asymptotic maximum of the Airy1 process. Bernoulli
  31(2025), no. 4, 2624–2648."
- The bibliography's only other Pu entry is [7] "Chen, L. and
  Pu, F.: Two-time spatial decorrelation for the flat KPZ fixed
  point. arXiv:2607.17113, 2026" — a different work (2026, the
  mixing bound's source, concept 1.2.493), not this mention's
  denotation: the mention's year is 2025 and its surname set is
  Pu alone.

## The identified work

**Fei Pu, "Ergodicity, CLT and asymptotic maximum of the Airy_1
process", Bernoulli 31 (2025), no. 4, 2624–2648.** Solo-authored
(Pu, F. — the citing paper's second author, of Beijing Normal
University, per Chapter 53's record). Its title carries both
spends: the asymptotic maximum (the first-order law) and the
ergodicity (the association). Whether an arXiv form exists was
not established by this leg — the citing bibliography prints
the journal form only; locating the text is the filing leg's
location step.

## Field-by-field verdicts

- **Key** — `m:pu||2025` is the mention-key form (surname Pu,
  year 2025) of Paper 035's [15]. MATCH.
- **Authors** — the record's "Pu et al." is the mention
  extractor's standing form for a bare surname; the citing text
  names no co-author, and the bibliography resolves the byline
  to one author, Fei Pu. The surname matches; the "et al."
  contradicts nothing the record's source carried — it is an
  artifact of the extraction, corrected here on the record.
  MATCH (byline resolved: solo).
- **Year** — 2025 = Bernoulli 31(2025). MATCH.
- **arXiv ID** — null in the record and null in its source: the
  citing bibliography prints no arXiv ID for [15]. The null
  contradicts nothing. (ArXiv form unchecked by this leg — see
  above.)
- **cited_by_chapters** — [53] = the chapter whose text is the
  mention's source. MATCH.

## Uniqueness (the work stands filed nowhere)

- queue.jsonl searched entire: rank 76 is the only Pu record.
- chapter_records.json: no chapter carries the work's title.
- research.phext searched entire: the title stands nowhere;
  Pu (2025) stands only inside Chapter 53's own scrolls, as the
  mention itself.
- The walk's distillations searched: no leg has filed,
  frontiered, or named this work.
- No competing Pu 2025 work stands in any held record: Paper
  035's bibliography holds exactly one.

## Disposition: RESOLVES UNFILED — sweep stops, no marking

The rank is left **queued**, byte-identical, per the standing
form: the filing is dispatched as its own leg with the full
pre-processed shape. No duplicate (no filed work is denoted),
no non-work (a work is denoted). Tasks note appended to
26.7.9/9.12.20/17.6.9; tasks.phext rebuilt CURRENT. No TLUF,
phextura, or mastery legs — no tracker change.

## Tally

- Ranks identified: 76 (one) — resolved unfiled, still queued.
- Walk ranks resolved stand at 75/624 (60 filed + 4 duplicates
  + 6 non-work + 1 deferred-no-public-text + 4
  deferred-no-source), by the queue's own census — unchanged by
  this leg, since the resolves-unfiled form marks nothing.
- Fetches: 1 (the citing paper's arXiv HTML). research.phext
  untouched; queue 624 lines preserved, unmarked.
