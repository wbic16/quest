# Distillation — Zehavi, "The Chabauty–Kim dimension inequality via noncommutative Iwasawa theory"

Source read in full: `paper.txt`, the arXiv HTML extraction of arXiv:2611.18218v1 (~36,500 words in the extraction; math is duplicated in the extraction as stacked plain text plus a LaTeX string, and the LaTeX strings are legible throughout — see "Extraction caveats" at the end for the few places where the *paper/extraction itself* is inconsistent).

---

## 1. BIBLIOGRAPHIC

- **Title (exact):** "The Chabauty–Kim dimension inequality via noncommutative Iwasawa theory"
- **Author:** Sa'ar Zehavi (written "Sa'ar Zehavi"; email given in a footnote: saarzehavi@gmail.com)
- **Affiliation (as stated):** Max Planck Institute for Mathematics
- **arXiv ID / version:** arXiv:2611.18218v1
- **Class:** [math.NT]
- **Submission date (as stamped on the HTML):** 13 Nov 2026
- **MSC / keywords:** none stated in the extracted text (no MSC line, no keyword line appears).
- **Page count:** not stated in the extracted text. (The AI Declaration mentions a separate, earlier "dense shorter draft (33-page long)" — that is *not* a page count for this paper and should not be recorded as one.)
- **Licence stamp:** arXiv.org perpetual non-exclusive license.

### Section structure

- **Abstract** — states the main inequality, the method (noncommutative Iwasawa theory bounding $H^2$ via kernels of Iwasawa operators on representations of the generalized symplectic group), the "no restriction on endomorphism ring or Tate-module Galois image" claim, and the consequences (finiteness of Chabauty–Kim loci at all sufficiently large levels; Mordell over $\mathbf{Q}$ recovered via Chabauty–Kim).
- **§1 Introduction**
  - §1.1 *Motivation and main results* — sets up the ambient principally polarized abelian variety $\mathcal{A}/\mathbf{Q}$, its Tate module and the factorization through $\mathrm{GSp}_{2g}$; states Theorem 1.1; reviews Kim's diagram (1), the dimension condition (2), Kim's finiteness argument, Conjecture 1.3 (Kim's conjecture), prior cases; then "Our main results": Theorem 1.4 and Corollary 1.5.
  - §1.2 *Proof Ideas* — §1.2.1 the bound on $H^2(G_{\mathbf{Q},\Sigma},V_{\lambda,s})$ (five steps I–V); §1.2.2 the bound on $H^2(G_{\mathbf{Q},\Sigma},L_n)$ via character theory of $\mathrm{USp}(2g)$ and averaging.
  - §1.3 *Plan of Paper*; Acknowledgements; **AI Declaration** (see §5 below).
- **§2 From Galois cohomology to kernels of Iwasawa operators**
  - §2.1 Iwasawa theoretic setup (congruence subgroups, Bogomolov facts, uniform decomposition $\Gamma = Z_c \times H_c$, Iwasawa algebras $\Omega$, $\Lambda$).
  - §2.2 The Iwasawa module $\mathcal{X} = H^2_{\mathrm{Iw}}(K_\infty/F;\mathbf{Z}_p(1))$ and its rational version $X$ — finite generation (Prop. 2.14) and torsionness (Prop. 2.17, via Lim's criterion Thm. 2.16).
  - §2.3 From Galois cohomology groups to kernels of Iwasawa operators — Theorem 2.18 (duality isomorphism), Corollary 2.19, the trivial bound (Prop. 2.20), noncommutative Weierstrass preparation (Prop. 2.21) and the bad-weight corollary (Cor. 2.22).
- **§3 Uniform bounds on Iwasawa operator kernels**
  - §3.1 The universal enveloping algebra $\mathcal{U}(\mathfrak{h})$ of the symplectic Lie algebra and its central reduction $R_\lambda$ (centre $\mathcal{Z}\cong\mathbf{Z}_p[c_1,\dots,c_g]$, Harish–Chandra, Lazard comparison map, Ardakov–Wadsley affinoid Verma faithfulness, Cor. 3.26 injectivity).
  - §3.2 The nontrivial bound — §3.2.1 reduction of $\dim\ker\eta|_{V_{\lambda,s}}$ to graded pieces of $\overline{R_\lambda}=R_\lambda/pR_\lambda$ (Lemma 3.28, Prop. 3.29, Jacobson density Thm. 3.30 / Cor. 3.31, Claim 3.32); §3.2.2 Hilbert-series bound $\dim_{\mathbf{F}_p}\mathrm{gr}_m\overline{R_\mu}\ll_g m^{D-g-1}$ (Props. 3.33, 3.34).
  - §3.3 Proof of Theorem 1.1 (assembly: trivial + nontrivial bounds, $E=\bigcup_i E_i$).
- **§4 The Chabauty–Kim dimension inequality via character sum cancellations**
  - §4.1 Auxiliary character estimates — $\mathrm{USp}(2g)$, Filip's character formula (Thm. 4.7), $b_n\asymp \alpha^n/n$ (Prop. 4.5), multiplicity bound (Prop. 4.9), Casimir second-moment estimate (Prop. 4.14, via Thm. 4.13), and the assembled proof of Theorem 1.4.
  - §4.2 Proof of Kim's conjecture — de Rham side lower bound (Prop. 4.15), étale/Selmer side upper bound via the Euler characteristic formula (eqs. (43)–(44)), the complex-conjugation eigenspace bound $\dim L_k^- = b_k/2 + O(\alpha^{n/2}/n)$ (Prop. 4.16; cf. Remark 4.17), and the final proof of Corollary 1.5.
- **References** — 35 numbered entries [1]–[35] (full list in §7 below), plus two citation keys used in the text (`MilneADT`, `EllenbergHastSolvable`) that do **not** appear as numbered entries in the extracted bibliography — see caveats.

---

## 2. MAIN THEOREMS

Standing notation for §1–§3: $S$ is a finite set of rational primes; $p\notin S$ is an **odd** auxiliary prime; $\Sigma := S\cup\{p,\infty\}$; $G_{\mathbf{Q},\Sigma} := \mathrm{Gal}(\mathbf{Q}_\Sigma/\mathbf{Q})$; $\mathcal{A}/\mathbf{Q}$ is a principally polarized $g$-dimensional abelian variety with good reduction outside $S$; $V := T_p\mathcal{A}\otimes_{\mathbf{Z}_p}\mathbf{Q}_p$ with Weil-pairing symplectic form $\omega$; the Galois representation $\rho_V : G_{\mathbf{Q},\Sigma}\to\mathrm{GL}(V)$ factors through $\mathrm{GSp}(V,\omega) = \mathrm{GSp}_{2g,\mathbf{Q}_p}(\mathbf{Q}_p)$. For a descending tuple $\lambda=(\lambda_1\ge\cdots\ge\lambda_g\ge 0)$ of non-negative integers, $V_\lambda$ is the corresponding irreducible representation of $\mathrm{Sp}_{2g,\mathbf{Q}_p}$, and $V_{\lambda,s}$ is the irreducible representation of $\mathrm{GSp}_{2g,\mathbf{Q}_p}$ of **weight $s$** (centre $tI$ acts as $t^s$) restricting to $V_\lambda$; it is endowed with the Galois structure via $G_{\mathbf{Q},\Sigma}\to\mathrm{GSp}_{2g}(\mathbf{Q}_p)\to\mathrm{GL}(V_{\lambda,s})$. Further: $d_\lambda := \dim_{\mathbf{Q}_p}V_{\lambda,s}$, $\|\lambda\|^2 := \sum_{i=1}^g\lambda_i^2$, $D := \dim\mathrm{Sp}_{2g,\mathbf{Q}_p} = 2g^2+g$.

### Theorem 1.1 (Main theorem)
> There is a finite set of weights, $E\subseteq\mathbf{Z}$, such that for all irreducible representations $V_{\lambda,s}$ of $\mathrm{GSp}_{2g,\mathbf{Q}_p}$ with $s\notin E$, one has
> $$\dim_{\mathbf{Q}_p} H^{2}(G_{\mathbf{Q},\Sigma},V_{\lambda,s}) \ll \min\left\{d_{\lambda},\ \dfrac{(1+\|\lambda\|)^{D-g-1}}{d_{\lambda}}\right\},$$
> where the bound $\dim_{\mathbf{Q}_p} H^{2}(G_{\mathbf{Q},\Sigma},V_{\lambda,s}) \ll d_{\lambda}$ holds for all $s$.

(The implied constant is not made explicit in the statement; in the proof it absorbs the number $q$ of generators of the Iwasawa module $X$.) Proof in §3.3; the two bounds are respectively Prop. 2.20 (trivial, all $s$) and Theorem 3.1 (nontrivial).

### Conjecture 1.3 ([20, Conjecture 1, p. 96] — Kim's conjecture, as quoted)
> Notations as above [Kim's diagram (1) for a smooth quasi-projective curve]. There exists some $n\geq 1$, possibly large, for which (2) holds,
where (2) is the dimension inequality $\dim H^{1}_{f}(G_{\mathbf{Q},\Sigma},U_{n}^{\mathrm{ét}}) < \dim U_{n}^{\mathrm{dR}}/F^{0}$.

### Theorem 1.4 (power-saving bound)
Specializing to $C/\mathbf{Q}$ smooth projective geometrically connected of genus $g\ge 2$, $p$ odd: let $\mathfrak{n} := \mathrm{Lie}(U^{\mathrm{ét}})$, $L := \mathrm{gr}\,\mathfrak{n}$, $L_n$ its $n$-th graded piece (a finite-dimensional $\mathbf{Q}_p$-representation of $G_{\mathbf{Q},\Sigma}$), $b_n := \dim_{\mathbf{Q}_p} L_n$.
> There is a constant $A := A(p,S,\mathcal{C})$, such that for all $n\geq 1$, one has:
> $$\dim H^{2}(G_{\mathbf{Q},\Sigma},L_{n}) < A\cdot b_{n}\cdot n^{-\frac{1}{D+1}}.$$

**Precision note / internal inconsistency to flag for the tracker:** in the restatement of Theorem 1.4 inside §4.1 (immediately before "Proof of Theorem 1.4") the extraction reads $H^2(G_{\mathbf{Q},\Sigma},L_n) \ll b_n\cdot n^{-\frac{1}{2(D+1)}}$ — exponent $-\tfrac{1}{2(D+1)}$ — whereas Theorem 1.4 as stated in §1, the summary in §1.2.2, and the actual optimization in both §1.2.2 and the §4.1 proof (balancing $b_nR^{D-1}/\sqrt n$ against $b_nR^{-2}$ at $R = n^{1/(2(D+1))}$) all yield $n^{-1/(D+1)}$. The §4.1 restatement exponent appears to be a typo in the paper (or an extraction artefact); the proved/stated-in-§1 exponent is $-\frac{1}{D+1}$.

### Corollary 1.5 (Kim's conjecture in the projective case; Mordell)
> The Chabauty–Kim condition holds for all $n$ large enough in the smooth projective geometrically connected case, for any odd auxiliary prime $p$. Hence, Conjecture 1.3 is true in this setting. In particular, the Chabauty–Kim method recovers the Mordell conjecture (now Faltings' theorem [14]) for smooth projective geometrically connected curves over $\mathbf{Q}$.

And the headline statement (Abstract), quoted exactly:
> For every odd prime $p$ of good reduction, we prove that
> $$\dim H_{f}^{1}(G_{\mathbf{Q},\Sigma},U_{n}^{\mathrm{ét}}) < \dim(U_{n}^{\mathrm{dR}}/F^{0})$$
> for all sufficiently large $n$, where $U_{n}^{\mathrm{ét}}$ and $U_{n}^{\mathrm{dR}}$ are the $n$'th lower central series truncations of the $\mathbf{Q}_p$-pro-unipotent geometric étale, and de Rham fundamental groups of $C$, and $\Sigma$ is any finite set of places containing $p$, $\infty$, and the primes of bad reduction.
> … Consequently, the Chabauty–Kim loci are finite at all sufficiently large levels, recovering the Mordell theorem over $\mathbf{Q}$ through the Chabauty–Kim method.

Quantifiers, precisely: $C/\mathbf{Q}$ smooth **projective geometrically connected**, genus $\ge 2$, with a **rational basepoint** $b\in C(\mathbf{Q})$ (in §4.2 the basepoint is written $b\in\mathcal{C}(\mathbf{Z}[1/S])$ for the chosen integral model $\mathcal{C}$); $p$ any **odd** prime of good reduction; the inequality holds **for all sufficiently large $n$** (not all $n$), with "large enough" depending on the curve. Note the abstract says "lower central series truncations" while the body (Def. 1.2) defines the **descending central series (DCS)** filtration $U^{n+1} := \overline{[U,U^n]}$, $U_n := U/U^{n+1}$ — same filtration, two names.

### Load-bearing numbered results inside the proof

- **Theorem 2.2** ([32, Theorem 1.1(c)] — Pink, cited as "due to Bogomolov"): $\Gamma_{\mathcal{A},p} := \mathrm{Im}(\rho_{\mathcal{A},p})$ is open in $\mathbf{G}(\mathbf{Q}_p)$ in the $p$-adic topology, where $\mathbf{G}$ is the Zariski closure of $\Gamma_{\mathcal{A},p}$.
- **Theorem 2.3** ([7, Theorem 3] — Bogomolov): with $\mathfrak{r} := \mathrm{Lie}(\mathbf{R})$, $\mathbf{R} := \mathbf{G}^\circ$, one has $\mathfrak{r} \supseteq \mathbf{Q}_p\cdot I$ (the Lie algebra contains the scalars).
- **Theorem 2.4** (proved in the paper): for $c\gg 1$, the level-$c$ congruence subgroup $\Gamma_{\mathcal{A},p}(c)$ is **uniform**, and $\Gamma_{\mathcal{A},p}(c) = Z_c \times H_c$ with $Z_c := (1+p^c\mathbf{Z}_p)\cdot I$ and $H_c := \Gamma_{\mathcal{A},p}(c)\cap\mathrm{Sp}_{2g}(\mathbf{Z}_p)$. (Uses $p$ odd: unique square roots in $1+p^c\mathbf{Z}_p$ via Hensel.)
- **Proposition 2.8** ([25, Theorem A.1(a),(b)] — Lim): the Iwasawa algebras $\Omega = \mathbf{Z}_p[[\Gamma]]$ and $\Lambda = \Omega[1/p]$ are (left and right) noetherian domains.
- **Proposition 2.14:** $\mathcal{X}$ and $X$ are finitely generated over $\Omega$/$\Lambda$. (Proof: Iwasawa Shapiro lemma + compact Nakayama; finiteness of $H^2(G_{F,\Sigma_F},\mu_p)$ from Milne ADT I Cor. 4.15; $p$-cohomological dimension $\le 2$ for odd $p$.)
- **Theorem 2.16** (Lim's criterion; [25, Lemma 7.1, (a) iff (c)]): for a $\Sigma_L$-admissible $p$-adic Lie extension $L_\infty/L$ and $T$ a finite free $\mathbf{Z}_p$-module with continuous $G_{L,\Sigma_L}$-action, $H^2_{\mathrm{Iw}}(L_\infty/L;T)$ is torsion over $\mathbf{Z}_p[[\Gamma_L]]$ iff $H^2(G_{L_\infty,\Sigma_{L_\infty}}; T\otimes\mathbf{Q}_p/\mathbf{Z}_p) = 0$.
- **Proposition 2.17:** $\mathcal{X}$ and $X$ are torsion. (Proof reduces, via Thm. 2.16, to $H^2(G_{K_\infty,\Sigma_{K_\infty}};\mu_{p^\infty}) = 0$, proved via Kummer theory: the group is a colimit of Brauer-group $p$-primary parts, killed by adjoining $p$-power roots of unity, using local invariant maps $\mathrm{inv}_{E_v}$ and multiplication-by-degree under restriction; archimedean places contribute nothing since $p$ is odd and $\mathrm{Br}(\mathbf{R}) = \mathbf{Z}/2$.)
- **Theorem 2.18** (the key duality/reduction): for $W$ a finite-dimensional $\mathbf{Q}_p$-representation of $G_{F,\Sigma_F}$ whose action factors through $\Gamma$,
  $$H^{2}(G_{F,\Sigma_{F}};W)^{\vee} \cong \operatorname{Hom}_{\Gamma}(X,\ W^{\vee}(1)),\qquad W^{\vee}(1) := \operatorname{Hom}(W,\mathbf{Q}_p(1)).$$
- **Corollary 2.19:** if moreover $W$ is a $G_{\mathbf{Q},\Sigma}$-module whose restriction to $G_{F,\Sigma_F}$ factors through $\Gamma$, then $\dim_{\mathbf{Q}_p}H^2(G_{\mathbf{Q},\Sigma};W) \le \dim_{\mathbf{Q}_p}H^2(G_{F,\Sigma_F};W) = \dim_{\mathbf{Q}_p}\operatorname{Hom}_\Gamma(X, W^\vee(1))$. (First inequality: Hochschild–Serre, $H^2(G_{\mathbf{Q},\Sigma};W)$ is the invariants subspace.)
- **Proposition 2.20 (trivial bound):** for any finite-dimensional $\Lambda$-module $W$ of dimension $d$, $\dim_{\mathbf{Q}_p}\operatorname{Hom}_\Gamma(X,W) \ll d$. (From the evaluation embedding (13) $\operatorname{Hom}_\Gamma(X,W) \hookrightarrow \bigoplus_{i=1}^q \ker\delta_i|_W$, where $x_1,\dots,x_q$ generate $X$ and $0\ne\delta_i\in\Lambda$ are left annihilators, $\delta_i x_i = 0$.)
- **Proposition 2.21 (noncommutative Weierstrass preparation):** any $0\ne\delta\in\mathbf{Z}_p[[H_c]][[T]]$ decomposes as $\delta = P\cdot\eta$ with $P\in\mathbf{Z}_p[T]$ and $\eta\in\mathbf{Z}_p[[H_c]][[T]]$ such that $0\ne\eta(t)\in\mathbf{Z}_p[[H_c]]$ for every $t\in p\mathbf{Z}_p$.
- **Corollary 2.22:** with $E = E(\delta) := \{s\in\mathbf{Z} : P((1+p^c)^s - 1) = 0\}$ (a **finite** set), for any $\Lambda$-module $W_s$ of pure weight $s\notin E$, $\ker\delta|_{W_s} = \ker\eta|_{W_s}$.
- **Theorem 3.1 (the nontrivial bound):** let $0\ne\eta\in\mathbf{Z}_p[[H_c]][[T]]$ satisfy $0\ne\eta(t)\in\mathbf{Z}_p[[H_c]]$ for every $t\in p\mathbf{Z}_p$. Then for any $(\lambda,s)$-pair,
  $$\dim_{\mathbf{Q}_p}\ker\eta|_{V_{\lambda,s}} \ll \dfrac{(1+\|\lambda\|)^{D-g-1}}{d_\lambda}.$$
- **Theorem 3.11** ([1, §6.9, Prop. p. 507] — Ardakov–Wadsley): the Harish–Chandra / associated-graded diagram has exact rows and all vertical maps isomorphisms; in particular $\mathrm{gr}\,\mathcal{Z} \cong S(\mathfrak{h})^{\mathbf{H}} \cong S(\mathfrak{t})^{\mathcal{W}}$. **Remark 3.12:** Thm. 3.11 needs $p$ *very good* for the root system; for $\mathbf{H} = \mathrm{Sp}_{2g,\mathbf{Z}_p}$ (type $C_g$) every odd prime is very good [1, §6.8] — this is one place the oddness of $p$ is used.
- **Claim 3.13:** there are central generators with $\mathcal{Z} \cong \mathbf{Z}_p[c_1,\dots,c_g]$, $c_i\in\mathcal{F}_{2i}\mathcal{U}$.
- **Proposition 3.18:** $\overline{R_\mu} := R_\mu/pR_\mu$ is a domain (via Ardakov–Wadsley: $\mathrm{gr}\overline{R_\mu} \cong S(\mathfrak{h}_k)/(\bar q_1,\dots,\bar q_g)$ is a domain).
- **Theorem 3.24 (affinoid Verma faithfulness; [3, Theorem 5.4] — Ardakov–Wadsley):** for every $a\ge 1$ and $\mu\in\mathbf{Z}_p^g$, the affinoid Verma module $\widehat{V^\mu}$ is faithful as a $\mathbf{Z}_p[[H_a^{\mathrm{amb}}]]$-module.
- **Corollary 3.26:** for any $a\ge 1$, $\mu\in\mathbf{Z}_p^g$, the composed map $\pi_\mu : \mathbf{Z}_p[[H_a^{\mathrm{amb}}]] \xrightarrow{\iota_a} \widehat{\mathcal{U}} \twoheadrightarrow \widehat{R_\mu}$ (Lazard comparison followed by central reduction) is **injective**. Hence the central reduction $\eta_{\mu,t} := \pi_\mu(\eta(t))$ of a nonzero operator is nonzero.
- **Lemma 3.28:** there is an integer $d\ge 1$, **independent of $s$ and $\lambda$**, such that after clearing the maximal $p$-power divisor ($\theta_{\mu,t} := p^{-v}\eta_{\mu,t}$), the mod-$p$ reduction satisfies $\overline{\theta_{\mu,t}} \in \mathcal{F}_d\overline{R_\mu}$. (Proof uses compactness of the weight space $\mathbf{Z}_p^g\times p\mathbf{Z}_p$ and local constancy of the relevant discrete-valued functions.)
- **Proposition 3.29:** $\dim_{\mathbf{Q}_p}\ker\theta_{\mu,t}|_{V_{\mu,s}} \le d_\mu^{-1}\big(\dim_{\mathbf{F}_p}\mathcal{F}_{\lceil 2D\|\lambda\|\rceil + d}\overline{R_\mu} - \dim_{\mathbf{F}_p}\mathcal{F}_{\lceil 2D\|\lambda\|\rceil}\overline{R_\mu}\big)$. (Statement as extracted mixes $\mu$ and $\lambda$ for the same highest-weight parameter — see caveats.)
- **Theorem 3.30** (Jacobson density; [23, Thm. XVII.3.2] — Lang) and **Corollary 3.31:** $\mathcal{U}_{\mathbf{Q}_p}\to\mathrm{End}_{\mathbf{Q}_p}V_{\mu,s}$ is surjective; $N_\lambda := \mathrm{Im}(\mathcal{U}\to\mathrm{End}_{\mathbf{Z}_p}\mathcal{V}_{\lambda,s})$ is a lattice in $\mathrm{End}_{\mathbf{Q}_p}V_{\lambda,s}$, and $\mathrm{rank}_{\mathbf{Z}_p} N_\lambda/N_\lambda\theta = \dim_{\mathbf{Q}_p}\ker\theta|_{V_{\lambda,s}}\cdot d_\lambda$.
- **Claim 3.32:** the surjection $\mathcal{U}_{\mathbf{Q}_p}\twoheadrightarrow\mathrm{End}_{\mathbf{Q}_p}V_{\mu,s}$ is already attained at PBW filtration length $2D\lceil\|\lambda\|\rceil$; hence $\mathcal{F}_{2D\lceil\|\lambda\|\rceil + d}R_\lambda \twoheadrightarrow N_\lambda$.
- **Proposition 3.33:** $\dim_{\mathbf{F}_p}\mathrm{gr}_m\overline{R_\mu} \ll_g m^{D-g-1}$ — because $\mathrm{gr}\overline{R_\mu} \cong S(\mathfrak{h}_k)/(\bar q_1,\dots,\bar q_g)$ is generated in degree 1 and has Krull dimension $D-g$ (the quotient is the coordinate ring of the nilpotent cone $\mathcal{N}^*$; the dimension count uses a dominant map $\mathbf{H}_{\bar k}\times^{B_{\bar k}}\mathfrak{b}_{\bar k}^{\perp}\to\mathcal{N}^*_{\bar k}$ from [3, §4.6]). Crucially the bound is **independent of $\mu/\lambda$** even though $R_\mu$ depends on it.
- **Proposition 3.34:** $\mathrm{gr}\langle c_i - \zeta_\mu(c_i) : 1\le i\le g\rangle = \mathrm{gr}\,\mathcal{Z}$ in $\mathrm{gr}\,\mathcal{U} = S(\mathfrak{h})$, giving $\mathrm{gr}\,R_\mu \cong S(\mathfrak{h})/(q_1,\dots,q_g)$.
- **Proposition 4.5:** with $\alpha := g + \sqrt{g^2-1}$, for all $n\ge 1$, $b_n \asymp \alpha^n/n$ (where $\asymp$ is defined in Notation 4.4 as ratio $\to 1$).
- **Theorem 4.7** ([15, Prop. 4.4, Eq. (4.8)] — Filip): for all $u\in\mathrm{USp}(2g)$,
  $$\chi_n(u) = \dfrac{1}{n}\sum_{d\mid n}\mu(n/d)\,P_d\big(\chi_V(u^{n/d})\big),\qquad P_d(x) = \left(\tfrac{x+\sqrt{x^2-4}}{2}\right)^d + \left(\tfrac{x-\sqrt{x^2-4}}{2}\right)^d,$$
  where $\chi_n$ is the character of (the restriction to $\mathrm{USp}(2g)$ of) $L_n$, $\chi_V$ the standard character, $\mu$ the Möbius function, $P_d$ a rescaled Chebyshev polynomial.
- **Proposition 4.9:** for all $n\ge 1$ and all highest weights $\lambda$, $m_n(\lambda) \ll d_\lambda\, b_n\, n^{-D/2}$, where $m_n(\lambda)$ is the multiplicity of $V_{\lambda,n}$ in $L_n$. (Key analytic input: $\int_{\mathrm{USp}(2g)}|\chi_n|\,dk \ll b_n n^{-D/2}$ for probability Haar measure $dk$.)
- **Theorem 4.13** ([13, §25.4, Lemma 25.6] — Etingof lecture notes): the Casimir eigenvalue on $\chi_\lambda$ is $c_\lambda = \tfrac12\sum_{j=1}^g\lambda_j^2 + \sum_{j=1}^g (g-j+1)\lambda_j$.
- **Proposition 4.14 (second-moment estimate):** for all $n\ge 1$, $\sum_\lambda m_n(\lambda)\,d_\lambda\,\|\lambda\|^2 \ll n\,b_n$.
- **Proposition 4.15:** $\dim U_n^{\mathrm{dR}}/F^0 \gg \sum_{k\le n} b_k - g^n$. (Proof: $\dim U_n^{\mathrm{dR}} = \sum_{k\le n} b_k$ via Olsson's étale–de Rham comparison [11, Thms. 2.20–2.21]; $\dim F^0\mathrm{gr}_k U \le g^k$ from Kim [20, §3, p. 123].)
- **Proposition 4.16:** $\dim_{\mathbf{Q}_p} L_k^- = b_k/2 + O\big(\alpha^{n/2}/n\big)$, where $L_k^-$ is the $-1$-eigenspace of complex conjugation. (As extracted, the error term is written with $n$ although the statement quantifies over $k$ — see caveats. **Remark 4.17:** Kim [20, p. 123] already gives $\dim L_k^- = b_k/2$ exactly for odd $k$ by a Hodge-type argument; Prop. 4.16 gives the uniform $(1/2 + o(1))b_k$ bound for all $k$, and the author calls it "redundant" for Kim's conjecture but of independent interest.)

Also stated: **Definition 1.2** (DCS filtration, above); **Conjecture 1.3** (above). There are no other conjectures stated as hypotheses of the main results.

---

## 3. KEY OBJECTS

- **Pro-unipotent fundamental groups $U^{\mathrm{ét}}$, $U^{\mathrm{dR}}$** — the $\mathbf{Q}_p$-pro-unipotent geometric étale and de Rham fundamental groups of $C$ based at $b$; affine pro-algebraic $\mathbf{Q}_p$-group schemes, Tannaka dual to the neutral Tannakian categories of iterated extensions of the trivial local system (étale) resp. trivial bundle with integrable connection (de Rham). *Imported* from Kim [20, §1 p. 97, §2 p. 114]; used, not redefined, beyond the summary just quoted.
- **DCS truncations $U_n = U/U^{n+1}$** (Def. 1.2, *defined in the paper*): quotients by the (closed) descending central series $U^{n+1} := \overline{[U,U^n]}$. The étale truncation carries a $G_{\mathbf{Q},\Sigma}$-action; the de Rham truncation carries a Hodge filtration (with $F^0 := \mathrm{Fil}^0 U^{\mathrm{dR}}$) and Frobenius.
- **Selmer schemes / Chabauty–Kim diagram** — Kim's diagram (1): $\mathcal{C}(\mathbf{Z}[1/S]) \to \mathcal{C}(\mathbf{Z}_p)$ on top; bottom row $H^1_f(G_{\mathbf{Q},\Sigma}, U_n^{\mathrm{ét}})(\mathbf{Q}_p) \xrightarrow{\mathrm{loc}_p} H^1_f(G_{\mathbf{Q}_p}, U_n^{\mathrm{ét}})(\mathbf{Q}_p) \xrightarrow{\sim} U_n^{\mathrm{dR}}/F^0(\mathbf{Q}_p)$, with $\log_{\mathrm{BK}}$ the global Bloch–Kato logarithm, $j_n^{\mathrm{ét}}, j_{n,p}^{\mathrm{ét}}$ the Kummer maps, and $\Phi_p : \mathcal{C}(\mathbf{Z}_p)\to U_n^{\mathrm{dR}}/F^0(\mathbf{Q}_p)$ Kim's period map, rigid-analytic and Zariski-dense on each residue disk $]\bar x[$. *Imported wholesale* from Kim [20, Prop. 1 pp. 105–106, §2 pp. 118–120]; the paper explicitly defers the definitions. The **Chabauty–Kim locus** itself is not separately defined in this paper beyond this diagram and footnote 3 (which notes Kim's *stronger* conjecture, from [5, Conj. 3.1 and §8.1], that for large $n$ the locus eventually equals the integral points — **not** proved here; only the dimension inequality / finiteness is).
- **The dimension inequality (2)** — $\dim H^1_f(G_{\mathbf{Q},\Sigma},U_n^{\mathrm{ét}}) < \dim U_n^{\mathrm{dR}}/F^0$. When it holds, a nonzero algebraic function on $U_n^{\mathrm{dR}}/F^0$ vanishing on $\overline{\mathrm{Im}(\log_{\mathrm{BK}})}$ pulls back via $\Phi_p$ to a nontrivial Coleman function [6] on each residue disk, whose finitely many zeros bound the $S$-integral points in that disk — Kim's finiteness argument, reproduced in §1.1 from [20, §3].
- **Generalized symplectic group $\mathrm{GSp}_{2g}$ and its representations $V_{\lambda,s}$** — ambient group through which the Tate-module representation factors because Galois preserves the $\mathbf{Q}_p^\times$-line of the Weil pairing. Irreducibles are parametrized by (highest weight $\lambda$ for $\mathrm{Sp}_{2g}$, central weight $s$). *Standard theory, set up in the paper's introduction*; Weyl dimension formula used in Remark 3.2 via [17, Cor. 24.6].
- **Tate module $V = T_p\mathcal{A}\otimes\mathbf{Q}_p$** — rationalized $p$-adic Tate module of the ambient principally polarized abelian variety (in the application, $\mathcal{A} = \mathrm{Jac}(C)$), with $\rho_{\mathcal{A},p} : G_{\mathbf{Q},\Sigma}\to\mathrm{GSp}_{2g}(\mathbf{Q}_p)$. Standard; *used*.
- **The tower $K_a = \mathbf{Q}(\mathcal{A}[p^a])$, $K_\infty = \mathbf{Q}(\mathcal{A}[p^\infty])$, $F = K_c$** — *defined in the paper* (Notation 2.5). $\Gamma := \mathrm{Gal}(K_\infty/F) = \Gamma_{\mathcal{A},p}(c)$ for the fixed $c\gg 1$ of Thm. 2.4.
- **Noncommutative Iwasawa algebras $\Omega = \mathbf{Z}_p[[\Gamma]]$, $\Lambda = \Omega[1/p]$** (Def. 2.6, citing [3, §§2.4, 3.1]) — completed group rings of the uniform pro-$p$ group $\Gamma = Z_c\times H_c$; by Remark 2.7 (after [33, §4]) $\Omega \cong \mathbf{Z}_p[[H_c]][[T]]$ is a noncommutative power-series ring with **central** coordinate $T = \gamma_0 - 1$. Noetherian domains (Prop. 2.8, Lim [25]); rank/torsion for modules over such domains via the skew field of fractions (Def. 2.9).
- **Iwasawa cohomology and the module $\mathcal{X}$, $X$** (Defs. 2.11, 2.13; Iwasawa cohomology after Lim [25, §2]): $H^i_{\mathrm{Iw}}(K_\infty/F;M) := \varprojlim_{K_\infty\supseteq E\supseteq F} H^i(G_{E,\Sigma_E};M)$ under corestriction; $\mathcal{X} := H^2_{\mathrm{Iw}}(K_\infty/F;\mathbf{Z}_p(1))$, $X := \mathcal{X}[1/p]$. This is the single Iwasawa module whose $\Gamma$-equivariant maps *are* the $H^2$'s (Thm. 2.18).
- **Iwasawa operators and their kernels** — elements $\delta, \eta\in\Lambda$ or $\Omega$ acting on each $V_{\lambda,s}$ (through the $\Gamma$-action); $\ker\delta|_{V_{\lambda,s}}$ is the quantity actually bounded. Annihilators $\delta_i$ of generators $x_i$ of $X$ give the embedding (13); after Weierstrass preparation (Prop. 2.21) $\delta = P\eta$ with $\eta(t)\ne 0$ for all $t\in p\mathbf{Z}_p$, and $\ker\delta = \ker\eta$ off the finite bad-weight set $E(\delta)$ (Cor. 2.22). The central coordinate acts on a weight-$s$ module by $t_s := (1+p^c)^s - 1\in p\mathbf{Z}_p$, so $\eta$ acts via the specialization $\eta(t_s)\in\mathbf{Z}_p[[H_c]]$.
- **Universal enveloping algebra $\mathcal{U} = \mathcal{U}(\mathfrak{h})$, $\mathfrak{h} = \mathrm{Lie}(\mathrm{Sp}_{2g,\mathbf{Z}_p})$** (Def. 3.3, after Milne's Lie algebras notes [28]) — with PBW filtration $\mathcal{F}_\bullet$, pro-$p$ completion $\widehat{\mathcal{U}}$, centre $\mathcal{Z}\cong\mathbf{Z}_p[c_1,\dots,c_g]$ (Claim 3.13, via Thm. 3.11).
- **Harish–Chandra homomorphism and central character** (Defs. 3.14, 3.16; Remark 3.15): $\mathrm{HC}$ is the restriction to $\mathcal{Z}$ of the projection $\mathcal{U}\to\mathcal{U}(\mathfrak{t})$; the central character is $\zeta_\lambda := \mathrm{ev}_\lambda\circ\mathrm{HC} : \mathcal{Z}\to\mathbf{Z}_p$.
- **Central reduction $R_\lambda := \mathcal{U}/(c_i - \zeta_\lambda(c_i) : 1\le i\le g)$** (Def. 3.17, *defined in the paper*) — the quotient of $\mathcal{U}$ through which its action on $V_{\lambda,s}$ factors; $\overline{R_\lambda} := R_\lambda/pR_\lambda$ is a domain (Prop. 3.18) with $\mathrm{gr}\overline{R_\lambda} \cong S(\mathfrak{h}_k)/(\bar q_1,\dots,\bar q_g)$ of Krull dimension $D-g$.
- **Lazard comparison map** (Def. 3.20; Prop. 3.21) — the map $\mathbf{Z}_p[[H_c]] \to \widehat{\mathcal{U}}$ (for the ambient congruence subgroups $H_a^{\mathrm{amb}} = \ker(\mathrm{Sp}_{2g}(\mathbf{Z}_p)\to\mathrm{Sp}_{2g}(\mathbf{Z}_p/p^a))$) through which $\eta(t_s)$'s action on $V_{\lambda,s}$ factors. Named for Lazard; the definition/properties are imported via Ardakov–Wadsley [3].
- **Affinoid Verma module $\widehat{V^\mu}$** (Def. 3.23, after [3]) — the module whose faithfulness (Thm. 3.24) makes the Lazard-then-central-reduction map $\pi_\mu$ injective (Cor. 3.26), so a nonzero Iwasawa operator stays nonzero after central reduction.
- **$L = \mathrm{gr}\,\mathfrak{n}$, $L_n$, $b_n$, $m_n(\lambda)$** — associated graded of the Lie algebra of $U^{\mathrm{ét}}$; for a projective curve $L$ is the free Lie algebra on $V = H_1^{\mathrm{ét}}(\bar C,\mathbf{Q}_p)$ modulo the single quadratic relation dual to the cup product / Weil pairing ([11, Fact 3.14]); $L_n$ is pure of weight $n$ and decomposes as $L_n = \bigoplus_\lambda V_{\lambda,n}^{\oplus m_n(\lambda)}$.
- **$\mathrm{USp}(2g) = \mathrm{Sp}_{2g}(\mathbf{C})\cap\mathrm{U}(2g)$** (Def. 4.1, after [17]) — compact real form used for character theory; restriction from $\mathrm{Sp}_{2g,\mathbf{C}}$ preserves irreducibles (Prop. 4.2, Weyl's unitary trick).
- **Casimir $\mathfrak{C} = -\sum_{i=1}^D X_i^2$** (Def. 4.10, after Kirillov [22]) — central element acting on characters by the scalar $c_\lambda$ of Thm. 4.13; the engine of the second-moment estimate.
- **$H^2$ side / Euler characteristic** — the bridge from Selmer dimension to $H^2$: $\dim H^1(G_{\mathbf{Q},\Sigma},W) = \dim H^0 + \dim H^2 + \dim W^-$ (Milne ADT Ch. I Thm. 5.1), applied to $W = L_k$ with $H^0 = 0$ by purity of weight. This is where the $H^2$ bound enters the Chabauty–Kim inequality.

### How the claimed generality (no endomorphism / Galois-image restriction) is achieved — exactly as the paper does it
1. The only inputs about the Galois image $\Gamma_{\mathcal{A},p}$ are Bogomolov's two facts (Thms. 2.2, 2.3): openness in its *own* Zariski closure, and scalars in the Lie algebra of the identity component. No open-image (Serre-type), no CM, and no endomorphism-ring hypothesis is ever imposed.
2. From those, Thm. 2.4 produces, for $c\gg1$, a uniform congruence subgroup splitting as $\Gamma = Z_c\times H_c$ with $H_c\subseteq\mathrm{Sp}_{2g}(\mathbf{Z}_p)$ — the centre is split off using only that $p$ is odd (unique square roots of similitudes).
3. All representations bounded are representations of the **ambient** $\mathrm{GSp}_{2g,\mathbf{Q}_p}$, and the kernel bound of Thm. 3.1 is proved entirely inside the enveloping algebra of the **ambient** symplectic Lie algebra $\mathfrak{h} = \mathrm{Lie}(\mathrm{Sp}_{2g,\mathbf{Z}_p})$: the graded dimensions of $\overline{R_\lambda}$ are independent of $\lambda$ (Prop. 3.33), the PBW-degree bound $d$ of Lemma 3.28 is independent of $(\lambda,s)$, and the only curve/abelian-variety dependence enters through the finite generator/annihilator data $(q, \delta_1,\dots,\delta_q)$ of $X$ — absorbed into the implied constants and into $A = A(p,S,\mathcal{C})$.
4. The finite exceptional set $E\subseteq\mathbf{Z}$ of weights is produced from the annihilators (Cor. 2.22), not from any property of the Jacobian; in the application the weight is $s = n$, so $n\notin E$ for all large $n$.

---

## 4. PROOF ARCHITECTURE

**Step 0 — Kim's reduction (imported).** By Kim [20, §3, pp. 122–124], the Chabauty–Kim condition (2) reduces to comparing, graded piece by graded piece: $\dim H^1_f \le \sum_{k\le n}\dim H^1(G_{\mathbf{Q},\Sigma},L_k)$ (closed embedding $H^1_f\hookrightarrow H^1$ + DCS induction, eq. (43)) and $\dim U_n^{\mathrm{dR}}/F^0$ from below. The Euler characteristic formula turns $\dim H^1(L_k)$ into $\dim H^2(L_k) + \dim L_k^-$ (since $H^0(L_k) = 0$ by purity). So **everything reduces to a power-saving bound on $\dim H^2(G_{\mathbf{Q},\Sigma},L_n)$** plus the de Rham-side estimates.

**Step 1 — De Rham side (Prop. 4.15 + Prop. 4.16, §4.2).** $\dim U_n^{\mathrm{dR}}/F^0 \gg \sum_{k\le n} b_k - g^n$ (Olsson comparison [11] for $\dim\mathrm{gr}_k = b_k$; Kim's $\dim F^0\mathrm{gr}_k \le g^k$). And $\dim L_k^- = b_k/2 + o(b_k)$ (Prop. 4.16, via Filip's character formula applied to complex conjugation; Kim's Hodge argument gives exactly $b_k/2$ for odd $k$). Hence the Selmer side is $\le \sum_k \dim H^2(L_k) + \tfrac12\sum_k b_k + o(\cdot)$, the de Rham side is $\sum_k b_k - O(g^n)$, and since $b_k\asymp\alpha^k/k$ with $\alpha = g+\sqrt{g^2-1} > g$ (Prop. 4.5), the inequality (2) follows for large $n$ as soon as $\sum_{k\le n}\dim H^2(L_k)$ is $o(\sum b_k)$ with a power saving — precisely Theorem 1.4. Final assembly: proof of Cor. 1.5 via inequality (47).

**Step 2 — From $L_n$ to $V_{\lambda,s}$ (Theorem 1.4 from Theorem 1.1; §4.1).** Decompose $L_n = \bigoplus_\lambda V_{\lambda,n}^{\oplus m_n(\lambda)}$ (weight $s = n$). Two representation-theoretic inputs, both proved by compact-group character theory on $\mathrm{USp}(2g)$ using Filip's formula (Thm. 4.7): the multiplicity bound $m_n(\lambda) \ll d_\lambda b_n n^{-D/2}$ (Prop. 4.9, character orthogonality + the $L^1$ estimate $\int|\chi_n| \ll b_n n^{-D/2}$) and the second moment $\sum_\lambda m_n(\lambda)d_\lambda\|\lambda\|^2 \ll nb_n$ (Prop. 4.14, Casimir at the identity + Thm. 4.13). Then split $\sum_\lambda$ at $\|\lambda\| = R\sqrt n$: small $\lambda$ use Thm. 1.1's nontrivial bound and Prop. 4.9, giving $\ll b_n R^{D-1}/\sqrt n$ (lattice-point count in a $g$-dimensional ball); large $\lambda$ use the trivial bound $d_\lambda$ and Rankin's trick with Prop. 4.14, giving $\ll b_n R^{-2}$. Balancing at $R = n^{1/(2(D+1))}$ yields $\dim H^2(L_n) \ll b_n n^{-1/(D+1)}$ — Theorem 1.4. (Requires $n\notin E$, fine for large $n$.)

**Step 3 — From $H^2$ to Iwasawa-operator kernels (Theorem 1.1 reduction; §2).** This is where noncommutative Iwasawa theory enters.
- (a) Hochschild–Serre: $\dim H^2(G_{\mathbf{Q},\Sigma},W) \le \dim H^2(G_{F,\Sigma_F},W)$ for $F = K_c$ (Cor. 2.19).
- (b) The Iwasawa module $\mathcal{X} = H^2_{\mathrm{Iw}}(K_\infty/F;\mathbf{Z}_p(1))$ is finitely generated (Prop. 2.14) and torsion (Prop. 2.17, via Lim's criterion Thm. 2.16 and a Brauer-group vanishing argument).
- (c) Duality (Thm. 2.18, proved via Iwasawa Shapiro lemma and dualizing): $H^2(G_{F,\Sigma_F};W)^\vee \cong \operatorname{Hom}_\Gamma(X, W^\vee(1))$; for $W = V_{\lambda,s}$, self-duality of symplectic representations and the weight shift give $\operatorname{Hom}_\Gamma(X, V_{\lambda,2-s})$.
- (d) Generators $x_i$ + annihilators $\delta_i\in\Lambda$ give $\operatorname{Hom}_\Gamma(X,V_{\lambda,2-s}) \hookrightarrow \bigoplus_i \ker\delta_i|_{V_{\lambda,2-s}}$ (eq. (13)) — the trivial bound $\ll d_\lambda$ is immediate (Prop. 2.20).
- (e) Weierstrass preparation (Prop. 2.21, Cor. 2.22): replace each $\delta_i$ by $\eta_i$ with $\eta_i(t)\ne0$ for all $t\in p\mathbf{Z}_p$, at the cost of the finite bad-weight set $E = \bigcup_i E(\delta_i)$.

**Step 4 — The nontrivial kernel bound (Theorem 3.1; §3, the paper's core).** Five sub-steps (as laid out in §1.2.1):
- **I.** (done in Step 3(e)) $\ker\delta|_{V_{\lambda,s}} = \ker\eta|_{V_{\lambda,s}}$ for $s\notin E$, and $\eta$ acts via $\eta(t_s)\in\mathbf{Z}_p[[H_c]]$, $t_s = (1+p^c)^s - 1$.
- **II.** Lazard comparison $\mathbf{Z}_p[[H_c]]\to\widehat{\mathcal{U}}$ + central reduction: $\eta(t_s)$ maps to $\eta_{\lambda,s}\in\widehat{R_\lambda}$, and $\eta_{\lambda,s}\ne 0$ by Ardakov–Wadsley affinoid Verma faithfulness (Thm. 3.24 → Prop. 3.25 → Cor. 3.26 injectivity of $\pi_\mu$).
- **III.** Clear $p$-powers: $\theta_{\lambda,s} = p^{-v}\eta_{\lambda,s}$ has nonzero mod-$p$ reduction $\bar\theta_{\lambda,s}\in\overline{R_\lambda}$ lying in PBW filtration degree $\le d$ with $d$ **independent of $(\lambda,s)$** (Lemma 3.28, compactness of weight space).
- **IV.** Jacobson density (Thm. 3.30 → Cor. 3.31): with $N_\lambda$ the image of $\mathcal{U}$ in $\mathrm{End}_{\mathbf{Z}_p}\mathcal{V}_{\lambda,s}$ (a Chevalley lattice), $\mathrm{rank}_{\mathbf{Z}_p} N_\lambda/N_\lambda\theta = \dim\ker\theta|_{V_{\lambda,s}}\cdot d_\lambda$; Nakayama reduces this to an $\mathbf{F}_p$-dimension in $\overline{N_\lambda}$; Claim 3.32 (surjectivity already at PBW length $2D\lceil\|\lambda\|\rceil$) turns it into the difference of two filtration-piece dimensions of $\overline{R_\lambda}$ (Prop. 3.29).
- **V.** Hilbert series: that difference is $\sum_{m = 2D\lceil\|\lambda\|\rceil+1}^{2D\lceil\|\lambda\|\rceil+d}\dim_{\mathbf{F}_p}\mathrm{gr}_m\overline{R_\lambda}$, and $\dim_{\mathbf{F}_p}\mathrm{gr}_m\overline{R_\lambda} = O(m^{D-g-1})$ because $\mathrm{gr}\overline{R_\lambda}$ has Krull dimension $D-g$ (Props. 3.33, 3.34; Thm. 3.11). Summing $d = O(1)$ terms gives $\mathrm{rank} \ll (1+\|\lambda\|)^{D-g-1}$, hence $\dim\ker\eta|_{V_{\lambda,s}} \ll (1+\|\lambda\|)^{D-g-1}/d_\lambda$.

**Step 5 — Assembly (§3.3).** $E := \bigcup_{i=1}^q E_i$ is finite; for $s\notin E$ both bounds hold for every $i$, giving Thm. 1.1's $\min\{d_\lambda, (1+\|\lambda\|)^{D-g-1}/d_\lambda\}$.

### Proved here vs. imported — load-bearing imports by name
- **Kim [20] (2009)** — the entire Chabauty–Kim setup: diagram (1), Selmer schemes, $\log_{\mathrm{BK}}$, period map, Conjecture 1.3, the finiteness argument, the §3 reduction of (2) to $H^2$-bounds, $\dim F^0\mathrm{gr}_k \le g^k$, $\dim L_k^- = b_k/2$ for odd $k$. Also **Kim [19]** (thrice-punctured line), **Kim [21]** (CM elliptic curves via commutative Iwasawa theory), **Coates–Kim [9] (2010)** — CM Jacobians; and the *strategy* of Thm. 1.1 (reduction of $H^2$ dimensions to kernels of Iwasawa operators annihilating a torsion Iwasawa module) is explicitly "heavily inspired by" / follows [9]. **Balakrishnan–Dan-Cohen–Kim–Wewers [5]** — the stronger Chabauty–Kim-locus conjecture (footnote 3, not proved here).
- **Lim [25] (2017), [24] (2012)** — noncommutative/fine-Selmer Iwasawa theory: noetherian-domain property of $\Omega$ (Prop. 2.8), Iwasawa cohomology formalism, $\Sigma$-admissible extensions, the torsion criterion (Thm. 2.16), Shapiro-type isomorphisms used in Props. 2.14 and Thm. 2.18.
- **Ardakov–Wadsley [1] (2011), [2] (2019), [3] (2013)** — Thm. 3.11 (Harish–Chandra graded diagram), the Lazard comparison framework, affinoid Verma modules and their faithfulness (Thm. 3.24), the identification $\mathrm{gr}\overline{R_\mu} \cong S(\mathfrak{h}_k)/(\bar q_i)$ and the nilpotent-cone dimension input in Prop. 3.33.
- **Bogomolov [7] (1981) / Pink [32] (2004)** — Thms. 2.3 and 2.2 (the only Galois-image inputs).
- **Filip [15] (2013)** — the character formula for $L_n$ (Thm. 4.7) and the equivariant PBW input in Prop. 4.16's proof.
- **Corwin–Zehavi [11] (2024)** (the author's own prior paper, cited as [11]) — quadratic presentation of $L$ (Fact 3.14), Olsson's comparison as cited there (Thms. 2.20–2.21), strictness of DCS for the Hodge filtration (Cor. B.16).
- **Milne** — ADT (cited by key `MilneADT`): Euler characteristic formula (Ch. I Thm. 5.1), finiteness of $H^2$ with finite coefficients (I Cor. 4.15), étale-cohomology/Galois-cohomology identification (II Prop. 2.9) and Brauer-group embedding (II Prop. 2.1) in Prop. 2.17; ANT [26] and CFT [27] for cyclotomic degree facts and local invariant maps; Lie algebras [28] for $\mathcal{U}(\mathfrak{g})$ and PBW; Reductive groups [29] for absolute irreducibility.
- **Fu [16] (2024)** — bounds for homology of Iwasawa modules tensored with algebraic representations for products of principal congruence subgroups of $\mathrm{SL}_2(\mathbf{Z}_p)$: stated to be closely related and to contain ideas used in Thm. 3.1's proof, but **Fu's results are not used directly** (per §1.2.1 and the AI Declaration).
- **Others in supporting roles:** Dixon–du Sautoy–Mann–Segal [12] (uniform subgroups of $p$-adic Lie groups, in Thm. 2.4); Schneider–Teitelbaum [33] (noncommutative power-series presentation of $\Omega$); Jannsen [18] and Nekovář [30], Nikolaus–Scholze [31] (continuous cohomology / corestriction formalism, Remark 2.12); Lang [23] (Jacobson density); Fulton–Harris [17] (Weyl dimension formula; $\mathrm{USp}$); Kirillov [22] (Casimir); Etingof [13] (Casimir eigenvalue); Serre [34] (compact real forms); Besser [6] (Coleman functions); Bourbaki [8] (filtration language); Stacks Project [35] (§3.2.2); Faltings [14] (Mordell, as the recovered theorem).
- **Not present** (despite being natural guesses): Dan-Cohen–Wewers appear only as coauthors of [5]; **Venjakob and Coates–Schneider–Sujatha do not appear anywhere** in the paper or its bibliography; Lazard appears only through the "Lazard comparison map" as developed in Ardakov–Wadsley [3], not through a direct citation of Lazard.

---

## 5. STATED LIMITS

- **Unconditionality, as claimed:** the paper presents Thm. 1.1, Thm. 1.4 and Cor. 1.5 as **unconditional**. Kim's earlier deduction of the inequality assumed "either one of the Bloch–Kato or Fontaine–Mazur conjectures" ([20, §3] as reported in §1.1); **this paper assumes neither** — no Bloch–Kato, Fontaine–Mazur, or other named conjecture is listed as a hypothesis anywhere in the statements above. The $H^2$ bound that Kim had to conjecture is instead proved via the Iwasawa module $\mathcal{X}$.
- **$n$:** the dimension inequality is proved only **for all sufficiently large $n$** (Cor. 1.5, Abstract). No effective bound on "sufficiently large" is given. Thm. 1.4's bound itself is stated for all $n\ge 1$, but its proof applies Thm. 1.1 with weight $s = n$ and assumes $n\notin E$; the finite set $E$ is not computed.
- **$p$:** must be **odd**. Oddness is used at: Thm. 2.4 (unique square roots in $1+p^c\mathbf{Z}_p$), Prop. 2.14 ($p$-cohomological dimension $\le 2$ step), Prop. 2.17 ($\mathrm{Br}(\mathbf{R})[p^\infty] = 0$), and Remark 3.12 (every odd prime is very good for type $C_g$, so Thm. 3.11 applies). $p = 2$ is excluded throughout. In §1–§3, $p\notin S$ is an arbitrary odd auxiliary prime; in the application $p$ is an odd prime of good reduction for $C$.
- **$\Sigma$ / $S$:** $\Sigma = S\cup\{p,\infty\}$ where $S$ contains the primes of bad reduction of $\mathcal{A}$ (resp. of $C$); the abstract phrases $\Sigma$ as "any finite set of places containing $p$, $\infty$, and the primes of bad reduction."
- **Curve hypotheses:** smooth **projective geometrically connected**, genus $\ge 2$, over $\mathbf{Q}$, with rational basepoint. The quasi-projective / punctured case of Kim's original Conjecture 1.3 is **not** claimed: §1.1 first sets up smooth quasi-projective curves, but "Our main results" explicitly specialize to the projective geometrically connected case. Genus $\ge 2$ is essential (Remark 4.6: for an elliptic curve $b_n = 0$ for $n\ge 2$ and the asymptotics collapse).
- **Abelian-variety hypotheses (§§1–3):** $\mathcal{A}/\mathbf{Q}$ principally polarized, good reduction outside $S$. The symplectic/GSp formalism is tied to the principal polarization (Weil pairing). Explicitly **no** hypothesis on $\mathrm{End}(\bar{\mathcal{A}})$ or on the image of $\rho_{\mathcal{A},p}$ (Abstract; mechanism in §3 above).
- **Weights:** Thm. 1.1's nontrivial bound excludes a finite, unspecified set $E\subseteq\mathbf{Z}$ of weights $s$; only the trivial bound $\ll d_\lambda$ holds for $s\in E$. $E$ depends on the annihilators $\delta_i$ of $X$ (via Cor. 2.22), hence on $\mathcal{A}, p, S$; it is not made explicit or effective.
- **Constants:** all $\ll$ constants are inexplicit; $A = A(p,S,\mathcal{C})$ in Thm. 1.4. No effectivity is claimed anywhere.
- **What is not proved:** Kim's *stronger* conjecture that the Chabauty–Kim locus eventually **equals** the set of integral points ([5, Conj. 3.1], footnote 3) is mentioned only as background; this paper proves finiteness (dimension inequality), not equality of loci, and gives no algorithm/computation of integral points (though §1.1 notes the method "suggests how to determine" them when (2) holds).
- **Prop. 4.16** is flagged by the author himself as redundant for the main result (Remark 4.17: Kim's odd-$k$ argument suffices in principle); it is included as "elegant" and of "independent interest."
- **AI Declaration (verbatim substance, §1 after Acknowledgements):** the general strategy is the author's, "or perhaps of Coates and Kim [9, Introduction, penultimate paragraph]"; the reduction of $H^2$ dimensions to Iwasawa-operator kernels was carried out independently by the author about a year before this draft; the development of the nontrivial bound (Thm. 3.1) and its application to Thm. 1.4 "was carried out through a lengthy back-and-forth interaction with GPT 6 Astra (Open AI) on Ultra mode," after which the author generated a dense 33-page draft with Astra's help for examination; "[t]his draft was later written by the author without any use of LLMs, including without consulting the older version, except perhaps for discussions pertaining [to] standard ambient theory, and gathering the relevant references"; some aspects of this draft's proof of Thm. 3.1 differ from, and are less technical than, the preliminary draft. Also acknowledged: Peter Scholze suggested using the Weyl character formula to compare the trivial and nontrivial bounds (Remark 3.2).

---

## 6. EXAMPLES

There are **no worked examples, no computed cases, and no numerical computations** in the paper. Specifically:

- The only concrete families used are asymptotic test families inside remarks: $\lambda = m\rho$ ($m\ge 1$, $\rho = (g,g-1,\dots,1)$) in Remark 3.2, where $d_{m\rho} = (1+m)^{g^2}$ shows the nontrivial bound of Thm. 3.1 is asymptotically superior to the trivial bound exactly when $d_\lambda > (1+\|\lambda\|)^{g^2 - 1/2}$.
- Remark 4.6 discusses the degenerate genus-1 case ($\alpha = 1$, $b_n = 0$ for $n\ge 2$) as a sanity check on Prop. 4.5 — a limiting case, not an example of the theorem.
- Prior *computational* successes of Chabauty–Kim are cited as motivation only, not redone: $X_{\mathrm{ns}}^{+}(13)$ by quadratic Chabauty [4, Cor. 1.3] and the thrice-punctured line by motivic Chabauty [10, Thm. 1.2] (§1.1, footnote 3). Prior cases of Kim's conjecture are likewise cited, not reproved: thrice-punctured line [19, §3]; punctured CM elliptic curves of rank one [20, §4]; CM elliptic curves without rank restriction via commutative Iwasawa theory [21, Thm. 0.1]; curves with Jacobians isogenous to products of CM abelian varieties [9, Cor. 0.2]; solvable covers of $\mathbf{P}^1$ of genus $\ge 2$, incl. superelliptic curves [EllenbergHastSolvable, §9].

---

## 7. REFERENCES (full bibliography, as listed)

Numbered entries [1]–[35], first author + year + short title:

1. K. Ardakov & S. J. Wadsley (2011), "On irreducible representations of compact $p$-adic analytic groups" (arXiv:1102.2606).
2. K. Ardakov & S. J. Wadsley (2019), "$\widehat{\mathcal{D}}$-modules on rigid analytic spaces I" (journal vol. 747, pp. 221–275).
3. K. Ardakov & S. Wadsley (2013), "Verma modules for Iwasawa algebras are faithful" (arXiv:1308.5104).
4. J. Balakrishnan, N. Dogra, J. S. Müller, J. Tuitman & J. Vonk (2019), "Explicit Chabauty–Kim for the split Cartan modular curve of level 13", *Annals of Mathematics* 189(3), 885–944.
5. J. S. Balakrishnan, I. Dan-Cohen, M. Kim & S. Wewers (2018), "A non-abelian conjecture of Tate–Shafarevich type for hyperbolic curves" (vol. 372(1-2), 369–428).
6. A. Besser (2002), "Coleman integration using the Tannakian formalism", *Mathematische Annalen* 322, 19–48.
7. F. A. Bogomolov (1981), "Points of finite order on an abelian variety" (vol. 17(1), 55–72).
8. N. Bourbaki (1998), *Commutative Algebra*, Springer.
9. J. Coates & M. Kim (2010), "Selmer varieties for curves with CM Jacobians" (vol. 50(4), 827–852; arXiv:0810.3354).
10. D. Corwin & I. Dan-Cohen (2020), "The polylog quotient and the Goncharov quotient in computational Chabauty–Kim theory I", *Int. J. Number Theory* 16(08), 1859–1905.
11. D. Corwin & S. Zehavi (2024), "The unipotent Chabauty–Kim–Kantor method for relative completions" (arXiv:2411.18846).
12. J. D. Dixon, M. P. F. du Sautoy, A. Mann & D. Segal (1999), *Analytic pro-$p$ groups*, 2nd ed., Cambridge UP.
13. P. Etingof (no year in entry), "18.745: Lie groups and Lie algebras, I", MIT lecture notes (website).
14. G. Faltings (1983), "Endlichkeitssätze für abelsche Varietäten über Zahlkörpern", *Inventiones mathematicae* 73(3), 349–366.
15. S. Filip (2013), "The Lie algebra of the fundamental group of a surface as a symplectic module" (arXiv:1308.1529).
16. W. Fu (2024), "Sharp bounds for multiplicities of Bianchi modular forms" (vol. 200(1), 123–152; arXiv:2201.11190).
17. W. Fulton & J. Harris (2013), *Representation Theory: A First Course*, vol. 129, Springer.
18. U. Jannsen (1988), "Continuous étale cohomology" (vol. 280(2), 207–245).
19. M. Kim (2005), "The motivic fundamental group of the projective line minus three points and the theorem of Siegel", *Inventiones mathematicae* 161(3), 629–656.
20. M. Kim (2009), "The unipotent Albanese map and Selmer varieties for curves", *Publ. RIMS* 45(1), 89–133.
21. M. Kim (2010), "$p$-adic $L$-functions and Selmer varieties associated to elliptic curves with complex multiplication" (vol. 172(1), 751–759).
22. A. Kirillov (2008), *An Introduction to Lie Groups and Lie Algebras*, Cambridge Studies in Adv. Math. 113.
23. S. Lang (2002), *Algebra*, 3rd ed., GTM 211, Springer.
24. M. F. Lim (2012), "Poitou–Tate duality over extensions of global fields", *J. Number Theory* 132, 2636–2672.
25. M. F. Lim (2017), "Notes on the fine Selmer groups" (vol. 21(2), 337–362; arXiv:1306.2047).
26. J. S. Milne (2020), *Algebraic Number Theory*, version 3.08 (notes).
27. J. S. Milne (2020), *Class Field Theory*, version 4.03 (notes).
28. J. S. Milne (2013), *Lie Algebras, Algebraic Groups, and Lie Groups*, version 2.00 (notes).
29. J. S. Milne (2012), *Reductive Groups* (notes).
30. J. Nekovář (2006), *Selmer Complexes*, Astérisque, SMF.
31. T. Nikolaus & P. Scholze (2018), "On topological cyclic homology", *Acta Mathematica* 221(2), 203–409.
32. R. Pink (2004), "On the order of the reduction of a point on an abelian variety" (vol. 330(2), 275–291).
33. P. Schneider & J. Teitelbaum (2003), "Algebras of $p$-adic distributions and admissible representations", *Inventiones Mathematicae* 153(1), 145–196.
34. J. Serre (1987), *Complex Semisimple Lie Algebras*, Springer.
35. The Stacks Project Authors, *The Stacks Project* (website).

Additional citation keys used in the text but **not** appearing as numbered entries in the extracted bibliography: `MilneADT` (J. S. Milne, *Arithmetic Duality Theorems* — cited for I Cor. 4.15, I Thm. 5.1, II Prop. 2.1, II Prop. 2.9) and `EllenbergHastSolvable` (Ellenberg & Hast, on Kim's condition for solvable covers of $\mathbf{P}^1$, cited at §9 in §1.1). No year/title for these two could be read from the extracted text — see caveats.

---

## Extraction caveats (statements not read cleanly / internal inconsistencies)

1. **Theorem 1.4 exponent:** §1 statement, §1.2.2 summary, and both optimization computations give $n^{-1/(D+1)}$; the restatement inside §4.1 reads $n^{-1/(2(D+1))}$. Treated above as a typo/artefact; the §1 statement is quoted as authoritative.
2. **Proposition 4.16:** as extracted, $\dim_{\mathbf{Q}_p} L_k^- = b_k/2 + O(\alpha^{n/2}/n)$ — the error term uses $n$ where the quantified variable is $k$ (the proof proves $|\mathrm{tr}(\sigma|L_k)| \ll \alpha^{k/2}/k$ in substance; the proof text itself also mixes $n$/$k$). The mathematical content (error negligible vs. $b_k\asymp\alpha^k/k$) is unambiguous.
3. **Proposition 3.29:** the extracted statement mixes $\mu$ and $\lambda$ ($\ker\theta_{\mu,t}|_{V_{\mu,s}}$, $d_\mu^{-1}$, but $\|\lambda\|$ inside the filtration indices); these denote the same highest-weight parameter. Content is clear; literal transcription is not.
4. **Final proof of Cor. 1.5** attributes the power-saving bound to "Theorem 1.1" in one sentence where Theorem 1.4 is meant (the bound used is Thm. 1.4's). Similarly §4's chapter intro writes $\mathfrak{n} := U^{\mathrm{ét}}$ where $\mathrm{Lie}(U^{\mathrm{ét}})$ is meant.
5. **Bibliography gaps in extraction:** entries [1]–[35] are complete and legible, but the two keyed citations `MilneADT` and `EllenbergHastSolvable` have no corresponding entry in the extracted reference list, so their years/titles could not be verified from this text. A small number of journal names for entries [2], [5], [7], [9], [18], [21], [25] are not printed in the extraction (only volume/pages); they are reported above exactly as extracted, without guessing.
6. Everything else — in particular the Abstract, Theorems 1.1, 1.4, 2.4, 2.16, 2.18, 3.1, 3.24, 4.7, 4.13, Propositions 2.20, 2.21, 4.5, 4.9, 4.14, 4.15, and Corollary 1.5 — was read cleanly from the LaTeX strings embedded in the HTML extraction.
