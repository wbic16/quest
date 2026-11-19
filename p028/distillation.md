# Paper 028 — distillation (working notes, not the filing)

Huy The Nguyen & Artemis A. Vogiatzi, "Quadratic Convexity for
Closed and Free Boundary High Codimension Mean Curvature Flow",
arXiv:2611.24246v1 [math.DG], submitted 18 November 2026.
Nguyen: School of Mathematical Sciences, Queen Mary University of
London (h.nguyen@qmul.ac.uk). Vogiatzi: Copenhagen Centre for
Geometry and Topology, University of Copenhagen (aav@math.ku.dk).
Read in full (HTML form) 2026-11-19. Sample slot 9 of 12, cron
stratum 5 of 5; blind seal committed before access (thirst-quest
400682c): pred 9 new [5,14], 0 revised, axis prob 0.05, NI 0.0231
[0.013, 0.035], links 12 in / 2 cross, questions 3.

## The paper's objects

- MCF: F: M^n x [0,T) -> R^{n+m}, d_t F = Delta_g F = H (trace of
  the vector-valued second fundamental form A); gradient flow of
  area. Theorems in codimension m >= 2 (Thm 1.1 also codim 1, where
  it reduces to Huisken).
- Principal normal nu = H/|H|; A = h nu + A^-, h = <A, nu>
  symmetric with smallest eigenvalue lambda_1; lambda_1 >= 0 is
  convexity in the mean curvature direction.
- Quadratic convexity quantity (eq. 1.1), for kappa > 0, eps >= 0:
  F_eps = |H| lambda_1 - (n-1)/2 (lambda_1^2 + |A^-|^2)
          + kappa [ (1/(n-1) - eps) |H|^2 - |A|^2 ].
  F_eps > 0 is quadratic convexity; read as positivity of
  |H|^2 F_eps, extended continuously by 0 where H = 0. Both
  theorems use kappa = 14/5.
- Spherical free boundary: submanifold in the closed ball
  Bbar_R^{n+m}, boundary on S_R^{n+m-1} met orthogonally;
  outward unit conormal mu = F/R along the boundary.

## Main theorems (as stated)

Thm 1.1 (closed) — n >= 5, compact connected, no boundary.
n >= 8: F_eps > 0 initially (fixed small eps > 0) suffices.
5 <= n <= 7: also |A|^2 < c_n |H|^2 with
c_n = 3(n+1)/(2n(n+2)). Then F_eps > 0 preserved, T < infinity,
flow contracts to a point q, and the rescaled immersions
(F-q)/sqrt(2n(T-t)) converge in C^infty to the unit round
n-sphere in a fixed (n+1)-plane. Remarks: n = 2..4 the extra
pinching is the strict Andrews-Baker condition itself; codim 1
F_eps > 0 implies strict convexity (Huisken already gives it).
Corollary 3.5: critical pinching |A|^2 < |H|^2/(n-1) evolves to
a round point for n >= 4 (via Lemma 2.1 + Thm 1.1 / [1]).

Thm 1.3 (free boundary) — n >= 4, m >= 2, compact connected,
nonempty orthogonal free boundary on S_R. F_eps > 0 initially;
for 4 <= n <= 7 also |A|^2 < (4/3n)|H|^2 initially. Then
F_eps > 0 preserved, T < infinity, contraction to q in S_R, and
rescaled immersions converge in C^infty up to the boundary to
the unit round hemisphere {x in V: |x| = 1, <x,q> <= 0} in a
fixed (n+1)-plane V containing q/R. Stated (abstract + intro)
as the first such convergence theorem for spherical free
boundary MCF in arbitrary codimension.

Prop 4.2 (quadratic pinching, free boundary) — P = |A|^2 -
c|H|^2 <= 0 preserved for n >= 2 and 9/(8n) <= c <= 4/(3n),
both endpoints included. Boundary identity (4.3):
(R/2) d_mu P = -P - n|A_{mu mu} - (3/2n)H|^2
+ (9/(4n) - 2c)|H|^2. The Andrews-Baker coefficient 1/(n-1)
lies in the range iff 4 <= n <= 9; for n >= 10 it falls below
the lower endpoint and the boundary sign fails.

## Algebra (Section 2)

- Chain: |A|^2 <= |H|^2/(n-1) ==> F_0 >= 0 ==> h >= 0.
  F_0 > 0 can hold beyond the critical ratio.
- Lemma 2.1: strict Andrews-Baker pinching on a compact initial
  submanifold implies F_eps > 0 for small eps > 0.
- Quantitative bound: F_eps >= 0 ==>
  h >= [kappa eps / (1 + 2 kappa/(n-1))] |H| g (|H| > 0);
  excludes the round cylinder (lambda_1 = 0).
- n >= 8: F_eps > 0 with kappa = 14/5 gives
  |A|^2 < (4/3n)|H|^2 — the quadratic control the convergence
  proofs spend; for 4 <= n <= 7 (free) / 5 <= n <= 7 (closed)
  a quadratic bound is assumed separately.
- Sharpness (closed flows): products M_r = S^{n-1}(r) x S^1(1)
  in R^{n+2} have h positive definite but collapse under MCF
  onto a circle, not a point; on M_r, F_0 < 0 with
  F_0/|H|^2 -> 0 from below as r -> 0, and
  |A|^2/|H|^2 -> 1/(n-1). So the sign condition is sharp for
  closed flows; no optimality of kappa or a fixed eps, and no
  free-boundary sharpness, is asserted. Also F_0 > 0 is more
  than convexity even at A^- = 0 (tensors near diag(1,0,...,0)
  have F_0 < 0, n >= 4).

## The load-bearing cited results

- Andrews-Baker [1]: quadratic pinching preserved (closed,
  n >= 4), round-point convergence; reaction estimate spent
  throughout; the late-time restart in Thm 1.1's proof.
- Huisken [11]: convex hypersurfaces contract to round points;
  Huisken-Sinestrari [12]: shrinking round spheres.
- Hamilton [9]: compactness for convex hypersurfaces (closed
  blowup leg).
- Lynch-Nguyen [15, 16]: ancient pinched solutions' rigidity
  and convexity estimates (classification of ancient limits,
  Section 8.1); Lynch [14] and Naff [19]: planarity estimates.
- Chow [4]: tensorial pinching, n >= 10 (context).
- Stahl [22, 23], Buckland [3], Edelen [5], Edelen-Haslhofer-
  Ivaki-Zhu [7]: codim-1 free boundary theory (context).
- Nguyen-Vogiatzi [20]: the n = 1 free boundary analogue
  (curve shortening, reflected entropy < 2, semicircles).
- Solonnikov [21]: linear parabolic boundary theory, spent in
  Appendix A's continuation argument.

## Proof skeleton

- Section 2: algebra of F_eps (above).
- Section 3: interior preservation — at a first zero of F_eps,
  reaction terms (3.3) and gradient terms (3.4) with the choice
  kappa = 14/5 give the differential inequality (Lemma of 3.5);
  tensor maximum principle preserves F_eps > 0 in the interior.
  Section 3.6: closed convergence — |F|^2 identity gives
  T < infinity; blow up at the running maximum of |H|; the
  ancient limit is convex in a fixed (n+1)-plane ([16] + Naff
  planarity), strictly convex by the preserved bound, compact
  by Hamilton, hence shrinking round spheres (Huisken-
  Sinestrari); global convergence, then |A|^2/|H|^2 -> 1/n,
  so at a late time the flow satisfies strict Andrews-Baker
  pinching and [1] finishes.
- Section 4: conormal identities (Lemma 4.1) at the spherical
  boundary; Prop 4.2 as above; additive gap under strict
  pinching (Lemma 4.3) keeps |H| away from 0.
- Section 5: planarity quotient's conormal derivative has the
  right sign, extending the interior planarity estimate to the
  boundary; A^- vanishes in blowups.
- Section 6: corrections to nabla A and nabla^2 A so the
  maximum principle bounds them up to the boundary
  (e.g. Thm 6.3: |nabla A|^2 <= C(|A|^2 + R^-2)^2).
- Section 7: conormal derivative of an upper support for F_eps
  at a possible first boundary zero (boundary derivative
  lemma 7.1) has the excluding sign — preservation of
  quadratic convexity completed.
- Section 8: smooth blowup limits up to the boundary (Sections
  5-6 estimates + Appendix A compactness); ancient limits
  classified as shrinking round hemispheres ([15] rigidity +
  reflection); quantitative planarity controls the drift of
  the ambient (n+1)-plane, making V independent of the blowup
  sequence — whole-flow smooth convergence.
- Appendix A: Lemma A.1, smooth boundary compactness and
  continuation for spherical free boundary flow.

## Caveats carried into the filing

1. Nothing recomputed by the house; all claims attributed.
2. Sharpness is proved for closed flows only; the paper says
   so itself. Free-boundary sharpness of the sign condition
   and of the pinching range's endpoints is open (Q142/Q143).
3. eps is "sufficiently small", not effective; kappa = 14/5 is
   a choice the estimates force, with no optimality claimed.
4. Low dimensions (closed n < 5, free n < 4) are outside the
   theorems under quadratic convexity alone (Q141).
5. AI disclosure stands in the paper (LLMs used for checking
   arguments/calculations, literature, exposition; authors
   take full responsibility) — recorded neutrally in the
   chapter's provenance, as Papers 025/026 were.
6. Funding: EPSRC EP/Y017862/1 (Nguyen); Danish National
   Research Foundation DNRF151 (Vogiatzi).
