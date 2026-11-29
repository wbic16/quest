"""Paper 109 house check — numeric joints of Pambukyan & Nersisyan
(arXiv:2611.34905v1), recomputed from the definitions the paper prints."""
import math
# (1) exponential-weight factor: printed 2 log 2 ≈ 1.39 (Prop 3.4)
print("2*log2 =", round(2*math.log(2),4), "-> printed 1.39:", round(2*math.log(2),2)==1.39)
# (2) Gaussian optimal error P* = 4 kappa log(1/kappa) (Cor 3.3)
for k in (1e-3,1e-4):
    print(f"kappa={k}: 4k log(1/k) =", round(4*k*math.log(1/k),6), " 2k log(1/k) =", round(2*k*math.log(1/k),6))
# paper §6: at kappa=1e-4 optimal error is 0.66-0.72 x 4k log(1/k); filter 0.94 x 2k log(1/k)
v=4e-4*math.log(1e4); print("kappa=1e-4 window range:", round(0.66*v,6), "-", round(0.72*v,6), "; filter:", round(0.94*v/2,6))
# paper §6: at kappa=1e-3 optimal error printed 0.0172-0.0176 (Delta/sigma<=1)
v3=4e-3*math.log(1e3); print("kappa=1e-3 ratio of printed 0.0172-0.0176 to 4k log(1/k):", round(0.0172/v3,3), "-", round(0.0176/v3,3))
# (3) adjacent-switch cost from Prop 4.2: 1 - h/|mu_i-mu_j|, h = half-gap = Delta/2, gap = Delta -> 1/2
print("adjacent cost:", 1 - 0.5/1.0, "== printed 1/2")
# jump across one intervening mean (means -1,0,1): from -1 to 1, h of target on source side = 1/2? cost printed ~0.755-0.771 at optimum (limit form)
# Prop 4.2 limit for Gaussian: cost = 1 - h_ij/|mu_i-mu_j| with h the half-gap of mu_i on mu_j side = 0.5 (distance to midpoint 0) -> 1 - 0.5/2 = 0.75
print("jump cost limit (-1 to 1):", 1 - 0.5/2.0, "vs experiment 0.755-0.771 at finite m (approaches 0.75 from above)")
# (4) d-gap Gaussian cost multiplier 2d(2d-1): d=1 -> 2, d=2 -> 12
for d in (1,2,3): print(f"d={d}: 2d(2d-1) =", 2*d*(2*d-1))
# (5) centred-window / smoother gains printed: window 1.6-3.0x, smoother further 1.3-2.0x — internal ranges, no recompute; recorded
# (6) p_min^(m-1) -> 1 at optimum: symmetric chain, switch prob eps per step, p_min = 1-eps; m ~ log(1/kappa)/I scale; spot: eps=0.001, m=29
print("p_min^(m-1) spot (eps=0.001, m=29):", round((1-0.001)**28,4), "-> within printed 1-2.9% band for kappa<=1e-3:", (1-0.001)**28 >= 0.971)
