# Paper 036 — distillation and filing record (authored by Emise from the full read, 2026-11-24)

Paper: arXiv:2611.25367v1, Junyan Xiao & Jun Yu (both Peking
University; Yu also BICMR), "A proof of Casselman's comparison
conjecture", math.RT, submitted 19 Nov 2026. Protocol sample slot
12 of 12, far stratum 3 of 3 — this paper CLOSES the pre-registered
sample. Seal: quest commit 9ce752d (blind, title+abstract only).
Chapter 54 of research.phext. No restructure pass fires (standing
trigger: Paper 040 or 520 concepts; count after filing 508).
Download route: HTML form at https://arxiv.org/html/2611.25367v1
(read in full; saved at p036/paper036.html, text at
p036/paper036.txt).

## What the paper proves (from the full read)

- Setting: G a finite-index subgroup of G(R) for a connected linear
  reductive group over R; K from a Cartan involution; Q = LU a
  standard parabolic containing the minimal P = MAN; u, l the
  complexified Lie algebras.
- Theorem 1.1: for every Casselman–Wallach representation pi of G
  and every i >= 0, inclusion pi_K -> pi induces a topological
  L-equivariant isomorphism H_i(u, pi_K)^infty ~= H_i(u, pi). All
  differentials of C.(u, pi) have closed images; the homology is
  Casselman–Wallach for L. Corollary 1.2: the cohomological form,
  by Poincaré duality (§5).
- Corollary 1.3: with U = U(u), F_k = U/I_u^k, Tor_i^U(F_k,
  pi_K)^infty ~= Tor_i^U(F_k, pi) and Ext^i_U(F_k, pi_K)^infty ~=
  Ext^i_U(F_k, pi) for all k >= 1, i >= 0; natural in pi, compatible
  across k (Tor downward, Ext upward). k = 1 recovers Thm 1.1/Cor 1.2.
- Corollary 1.4: u^k C_j(u, pi) and u^k C^j(u, pi) are closed for
  all j >= 0, k >= 1 (algebraic spans, no closure taken).
- Corollary 1.5: for a principal series J = Ind_P^G sigma with
  smooth Bruhat filtration (J_a), on M = J_a and M = J_{a-1}/J_a the
  differentials have closed images, homology is Casselman–Wallach
  for L, and u^k M is closed in M.
- Proof route: the chain (1.3). (i) V = pi_K -> E = CJ_U(V), the
  u-adic completion: the I-adic completion functor is exact on
  finitely generated U(q)-modules (strong Artin–Rees, Lemma 2.2,
  after Stafford–Wallach), the completed chains are the chains for
  E, and exactness moves completion to homology, where u acts
  trivially (§2.1). (ii) E -> Ê: globalization by total weights —
  complete modules (Def 2.1) decompose by generalized central
  weights; a fixed weight stabilizes at a finite level because u
  raises weight height, so ordinary globalization on finite
  quotients assembles into the inverse-limit globalization (§2.2).
  (iii) Ê ~= CJ_U^infty(pi) by the finite-level globalization
  theorem of [CWYZ26]. (iv) q_pi : pi -> CJ_U^infty(pi) induces
  isomorphisms on homology (Thm 5.1): by duality (CJ_U^infty(pi))'
  = (pi')^[u] (5.1), so the transpose is the generalized-invariant
  inclusion, and Lemma 5.2 (dual quasi-isomorphism + closed range
  theorem => quasi-isomorphism; Hausdorff homology + open mapping
  => topological) transfers it. Reduction to principal series by
  devissage along finite P-stable filtrations of coefficients.
- The generalized-invariant comparison (1.4) for principal series
  duals is proved distributionally (§§3–4): the Bruhat filtration
  I_k of J' by supports in Z_k has graded pieces T_{O_w} of
  tempered distributions on single Q-orbits; Thm 3.1 gives
  H^i(u, D^[u]) ~= H^i(u, D) for every Bruhat subquotient D. The
  normal filtration F_p by transverse order has graded pieces
  G_{p,O} = tempered distributions on O tensored with Sym^p of the
  conormal bundle; §4 filters a graded piece further (Lemma 4.4:
  finite filtration with quotients T_K(Y_w) tensor finite-dim) and
  reduces to the scalar case — cohomology along unipotent fibers
  computed by a variant of Li–Liu–Yu's central-subgroup induction.
- §6: finite-dimensional coefficients (Prop 6.2, by devissage along
  F superset I_u F superset ... with trivial-action quotients, using
  the closed-image extension Lemma 6.1) yield Cors 1.3–1.4 (closedness
  read off H_0 Hausdorffness: u^k(F tensor pi) is a kernel); §6.2
  transfers closed images + CW homology to the Bruhat pieces via
  Thm 3.1 and Lemma 5.2, and closedness of u^k M via Prop 6.2.
- Prior art as the paper places it: minimal-parabolic case —
  Hecht–Taylor from minimal globalization; Li–Liu–Yu 2021 direct
  (distributions, Bruhat + transverse-order filtrations, on
  Casselman–Hecht–Miličić). Casselman claimed the general standard
  parabolic case, unpublished; broader form at Vogan Conj 10.3.
  This proof combines the Casselman–Jacquet route ([CWYZ26],
  [WY26], §2 here) with the distributional approach. Limits: real
  LINEAR reductive groups only.
- Acknowledgment (authors' statements, filed as stated): Thm 1.1
  and Cor 1.2 are folklore theorems of Casselman; the draft was
  written in June 2026 "without using AI"; Yu learned Cors 1.3–1.5
  from Casselman by email in Jan 2021, "shown here with
  AI-assistance"; AI assistance also used to audit the manuscript
  and revise proofs/exposition; Hang Xue obtained different proofs
  of Thm 1.1, Cors 1.2–1.3 with AI-assistance [Xue26]. Support:
  NSFC 12431001, 11971036.
- References (20): Abe 2012; Aizenbud–Gourevitch 2008; Borel–Tits
  1965; Casselman 1989; Casselman–Hecht–Miličić 2000; Casselman–
  Osborne 1978; Chan–Wu–Yu–Zhang 2026 [CWYZ26]; Chen–Sun 2021;
  Corwin–Greenleaf 1990; Hecht–Schmid 1983; Hecht–Taylor 1998;
  Li–Liu–Yu 2021; Năstăsescu–Van Oystaeyen 1979; Stafford–Wallach
  1982; Vogan 2008; Wallach 1988; Wallach 1992; Wu–Yu 2026 [WY26];
  Xiao 2026 (manuscript); Xue 2026 (preprint).

## Filing decisions (protocol §3 rules applied)

Cluster AR founded at 1.2.495–1.2.508 — 14 new concepts, 0 revisions:
- 495 Casselman's comparison theorem (Thm 1.1 + Cor 1.2)
- 496 the Casselman–Wallach representation (the quantified class)
- 497 the standard parabolic setting Q = LU (one setting concept:
  Levi and radical used apart only as halves of this decomposition)
- 498 Lie algebra homology H_i(u, pi)
- 499 the Harish-Chandra module pi_K
- 500 the smooth completion (-)^infty / Casselman–Wallach
  globalization (in every stated isomorphism; the comparison's hinge)
- 501 the Tor comparison isomorphism (split rule: stated and used
  apart from Ext, opposite compatibility direction)
- 502 the Ext comparison isomorphism
- 503 the truncated quotients F_k (instrument rule: named machinery
  carrying two result families)
- 504 closedness of u^k M in the (co)chain spaces (Cor 1.4)
- 505 the smooth Bruhat filtration (J_a) and its quotients
- 506 the principal series representation (split rule: used apart
  from its filtration — induction, duality, q_J)
- 507 the Casselman–Jacquet functor, algebraic CJ_U and smooth
  CJ_U^infty, with the complete modules and total-weight
  globalization of §2 folded as its machinery (instrument rule:
  used at three distinct points of chain (1.3) and again in §6.2)
- 508 the orbit comparison — Bruhat + normal filtrations with the
  scalar reduction (one machine, one output: Thm 3.1's
  generalized-invariant comparison consumed by §5)

Sensitivity filing (permitted alternative, recorded at 54.1.5 and
scored both ways): fold 506 into 505 (principal series into its
filtration — the fold the seal priced) AND fold 501+502 into one
derived-functor comparison concept: 12 new concepts, NI = 12/506
= 0.0237 (lands exactly on the sealed NI point). Headline: 14 new,
NI = 14/508 = 0.0276.

Axis actual: NO — judged in writing at filing (at 54.1.5, BEFORE
the score was computed): (a) centre of gravity — representation
theory of real reductive groups — is a field the model held no
slot for (toward); (b) no held concept is re-read to receive it and
every move is of a held kind — an isomorphism theorem for a functor
package, a filtration reduction, a closedness package (against);
(c) bridges to held ground run through shared machinery —
homological algebra (Tor/Ext, filtrations, completions) of kinds
the foundations already hold in kind (against). Two of three legs
against; a cluster founding is not by itself an axis (P011
precedent; far foundings 028/030/035 all filed no). Filed: axis = no.

Links: 16 internal, 0 cross-cluster. Internal: 495–496, 495–497,
495–498, 495–499, 495–500, 498–499, 498–500, 501–503, 501–499,
502–503, 502–499, 504–498, 505–506, 505–504, 507–495, 508–495.
Cross: none — kinship with held ground is at foundation level
(Tor/Ext, filtrations, completions), not a concept link, exactly as
the seal priced it. The seal's watch items both read and left
standing: §3 homological foundations are foundations upkeep
(1.3.358 laid down), not a concept revision; cluster E cohomology
is a cousin word, not the same claim. Revisions: 0, as sealed.

Questions opened: 3 — Q180 beyond the linear case / Vogan 10.3
generality (paper's own stated limit); Q181 a derived unification
of the three comparison families [synthesis]; Q182 effectivity —
vanishing ranges / finite-generation bounds transferred by the
comparison [synthesis]. Closed: 0. Questions count exact vs seal.

State machines (rule 13), 5, all stated, drawn in 54.1.2:
(1) the completion machine of §2.1 (Artin–Rees exactness);
(2) the total-weight globalization machine of §2.2;
(3) the Bruhat support dispatch of §3;
(4) the normal-filtration reduction of §§3–4;
(5) the duality transfer of §5 (Lemma 5.2).
Tracker total after: 187 (158 stated, 29 inferred).

Foundations (§3): 1.3.356 the Harish-Chandra module; 1.3.357 the
universal enveloping algebra and its augmentation ideal; 1.3.358
Tor and Ext; 1.3.359 a Fréchet space and strict exactness.
Defined word: 1.3.360 "globalization".

NOVELTY BY AUTHOR (at 54.1.5 and 1.5.6): Junyan Xiao: True +0,
False +0, Unknown +17, Fiction +0. Jun Yu: True +0, False +0,
Unknown +17, Fiction +0. (14 new concepts standing Unknown by
attribution + 3 questions opened = 17 each.) Opening balances:
both new to the tracker — drawn at (0,0,0,0) at this, their first
ingestion, before increments. (Jun Yu is an author of cited works
[LLY21], [CWYZ26], [WY26]; cited works are not ingested papers.)

Author check (rule 15, at 54.1.6): clean, no evidence found.
Reference list read entire (20 entries; representation-theory
literature throughout; no phext/CYOA/SBOR/Mirrorborn source).
Full text searched for phext terms (phext, scroll, coordinate
addressing, Exocortex, Mirrorborn): zero hits in the paper text.
Web searched for both authors and their names with phext: Jun Yu's
PKU/BICMR page lists the 2021 comparison theorem and his
representation-theory work; no phext tie found. Will's Twitter
archive searched for both names: no author found. Verdict on
evidence only: no evidence found. The paper's AI-assistance
statements are the authors' own, recorded at 54.1.3/54.1.6 as stated.

Oracle ledger (bookkeeping only): prior ~75% (68–82); after ~75%
(68–82); holds — no gate moved. Bar: prior
🟩🟩🟩🟩🟩🟩🟩🟨⬜⬜ ~75% (68–82); current identical. NOTE: the Paper
035 ledger entry in the builder repeated the stale ~62% figure;
the correction of record is the Paper 035 AFTER record's
baseline_discrepancy_note, and the 54.1.4/1.1.4 entry for this
paper states the standing ~75% and names the correction — the
stale figure is not repeated as this paper's prior.

Registry: 1299 entries — True 520 (427 stipulation, 93 verified),
Unknown 770 (671 attributed, 58 synthesis, 39 open, 2 estimate),
False 2 (both refuted, kind naive, Paper 033), Fiction 7.
research.phext sha256 (final, after detection fill):
9debd6a63e0d21bc2eb1abdb82f72da6a2c7489a16685151e4113553a277e284.
Singular audit residual: 0 (residual words, including the stale
57-word baseline backlog from Paper 035's vocabulary, entered in
singular-names.txt / singular-coined.txt at this pass).
Phextura shadow: base sync 0/0/0; transaction 28 inserts, 11
replaces, 0 removes; NI from log 0.027559 = canonical 14/508;
validate.py GREEN (content_bad [], char accounting ok, 0 dangling,
checksum ok).
