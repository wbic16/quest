# Paper 027 — distillation (working notes, not the filing)

Lam Doan, "Topological Properties of Cones with Small Entropy",
arXiv:2611.24863v1 [math.DG], 18 November 2026. CC BY 4.0.
Single author, Johns Hopkins University (ldoan5@jh.edu).
Acknowledges Jacob Bernstein (advisor). MSC 53C44, 53A10, 35J20,
35K93; secondary 57Q37. Read in full (HTML form) 2026-11-19.

## The paper's objects

- Hypersurface Σ ⊂ R^{n+1}, properly embedded; mean curvature
  H = −(div_Σ n)n (normal pointing inward where Σ bounds a
  domain). Gaussian area F(Σ) = (4π)^{−n/2}∫_Σ e^{−|x|²/4} dH^n;
  entropy λ(Σ) = sup over centres and scales of F. λ ≥ 1 always;
  λ = 1 iff a hyperplane; monotone non-increasing under MCF
  (Huisken).
- Regular cone C: open dense L(C) ⊂ S^n smooth, C is the cone
  over L(C), singularity only at 0. Link L(C) = C ∩ S^n, a smooth
  (n−1)-manifold. Flat cone: link = equatorial S^{n−1}.
- H(ε): regular cones with λ(C) < 1+ε. L(ε): their links, in the
  C^{2,α} topology. E: the equatorial spheres (rotations of the
  flat link), homeomorphic to RP^n.
- Self-expander: H = ½⟨x, n⟩; Σ_t = √t·Σ solves MCF, Σ_0 = C.
  Critical point of the weighted area E(Σ) = ∫ e^{|x|²/4}.
- Drift operator on an expander: ℒ = Δ + ½x·∇; the Jacobi-type
  operator ℒ_E for maps into a manifold (Bernstein–Wang [7]).

## Main theorems (as stated)

Thm 1.1 — there is ε(n) > 0 such that every regular cone
C ⊂ R^{n+1} (n ≥ 2) with λ(C) < 1+ε(n) has link diffeomorphic
to S^{n−1}. (Abstract and §3 state "topological sphere"; the
theorem box states "diffeomorphic" — see caveats.)
Thm 1.2 — for ε small, there is a retraction Ψ : L(ε) × [0,1]
→ L(ε) onto E, and the inclusion (L(ε), E) ↪ (H, E) induces
the zero map on relative homotopy groups π_N, N ≥ 1. Closing
remark: whether Ψ(·, t) stays in L(ε) for intermediate t — a
deformation retraction — is left open by the proof.

## The load-bearing cited results

- Ding [9]: every regular cone has a smooth self-expander,
  multiplicity one, weighted-area minimizing.
- Yao [17] (Guo's observation): two smooth self-expanders
  asymptotic to the same low-entropy cone coincide
  (Bernstein–Wang min-max degree [5]).
- White [16] regularity + Guo [12] sharpening: near-flat
  graphicality with slope constant C arbitrarily small as
  ε → 0.
- Bernstein–Wang [6]: compactness (Thm 2.3) for sequences of
  expanders; entropy coincidence λ(cone) = λ(expander)
  (Lemma 3.5); Proposition 2.4: asymptotic graphicality with
  |f| + |∇f| ≤ M|x|^{−1}.
- Bernstein–Wang [7]: the operator ℒ_E and its Dirichlet
  theory; trace at infinity tr^d_∞; Corollary 5.8 gives the
  solution with prescribed trace at infinity used at t = 1.
- Huisken [13]: monotonicity (entropy non-increasing).
- Colding–Minicozzi [2]: the entropy itself.
- Chen [8]: compactness for bounded-entropy sequences.
- Gromov [11], Li–Yau [15]: the analogy cited for Thm 1.2's
  method (shrink the expander's section instead of the link).

## Proof skeleton

Thm 1.1: take the unique expander Σ asymptotic to C.
Step 1 — ‖A_Σ‖_∞ < κ for any prescribed κ, ε small: else a
sequence with entropy → 1 and |A| ≥ κ somewhere; translate
the bad point to 0, Arzelà–Ascoli + monotonicity force the
limit flow to have entropy exactly 1, hence a hyperplane,
hence |A| = 0 — contradiction.
Step 2 — on Σ, f = |x|² has Hessian ≥ (2 − 4κ|H|)g > 0:
strictly convex and proper, so exactly one critical point,
a global minimum, within cκ of the origin.
Step 3 — Morse lemma: the level sets of f are spheres, the
topology is constant from the minimum to infinity, and the
link at infinity is read off: L(C) is a topological sphere.

Thm 1.2: for each link L take the sphere-section L^r of the
translated unique expander (translated so its minimum sits
at the origin); Ψ(L, t) = L^{r(t)}, r(t) = r/(1−t) for
t < 1, Ψ(L, 1) = L. Retracts onto E because the flat cone's
expander is the hyperplane. Continuity: interior t by
Bernstein–Wang compactness + the entropy coincidence; t = 1
by the asymptotic graphicality and the [7] trace theory —
the sphere-sections converge to the link because both are
traces at infinity of the same expander.

## Caveats carried into the filing

1. Thm 1.1 says "diffeomorphic"; the abstract, §3's
   statement and its conclusion say "topological sphere".
   The proof (Morse lemma on a smooth function) reads as
   giving smooth level sets; the filing states the theorem
   as the paper's theorem box states it and opens the
   wording as a question.
2. ε(n) is not effective: the proof is by contradiction and
   compactness; no explicit ε is computed.
3. Everything is codimension one; the entropy is defined in
   R^{n+m} but no theorem is stated there.
4. The deformation-retract strengthening is raised by the
   paper itself and left open.
5. No computation anywhere: nothing recomputed by the house;
   the theorems file on an attributed basis.
