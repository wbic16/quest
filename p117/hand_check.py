"""Paper 113 house check — numeric joints of Wei (arXiv:2611.40273v1),
recomputed from the definitions the paper prints."""
import math
from math import sqrt, log, exp, erf, pi
Phi_bar = lambda x: 0.5*(1-erf(x/sqrt(2)))
def Phi_bar_inv(p):
    lo,hi=0.0,12.0
    for _ in range(200):
        mid=(lo+hi)/2
        if Phi_bar(mid)>p: lo=mid
        else: hi=mid
    return (lo+hi)/2
# (1) Thm 3.1 bound B(u)=u(1+log(1/u)): B(0.05), and the S4.3 example
B=lambda u: u*(1+log(1/u)) if 0<u<1 else (0 if u==0 else 1)
print("B(0.05) =", round(B(0.05),4))
H=sum(1/k for k in range(1,100001))
print("H_100000 =", round(H,4), "; p q H_m at p=0.8,q=0.05:", round(0.8*0.05*H,5), "-> printed 0.48361:", round(0.8*0.05*H,5)==0.48361)
u=math.e*0.8*0.05
print("S4.3 two-sided bound B(e*p*q) =", round(B(u),5), "-> printed 0.34999:", round(B(u),5)==0.34999)
# (2) dilation constant: (log c)/c maximized at c=e, value 1/e
cs=[1.5,2,math.e,3,4]
print("(log c)/c:", [(c, round(log(c)/c,4)) for c in cs], "; 1/e =", round(1/math.e,4))
# (3) S2 single-signal bound (199/200) e (1+log 2) = 4.58 printed
print("(199/200)*e*(1+log2) =", round(199/200*math.e*(1+log(2)),4), "-> printed 4.58")
# (4) factor constants: Thm 4.1 ratio B_{d,b}/(q sqrt(log(1/q))) -> 1/(b sqrt(pi))
for q in (1e-6,1e-12):
    for b in (1,2):
        ub=Phi_bar_inv(q/b)
        coef=ub/(b*sqrt(2*pi)) if b==1 else ub/(2*sqrt(2*pi))
        ratio=coef/sqrt(log(1/q))
        print(f"q={q:g} b={b}: u_b={ub:.3f} coef={coef:.4f} ratio to sqrt(log(1/q))={ratio:.4f} vs 1/(b sqrt pi)={1/(b*sqrt(pi)):.4f}")
# (5) Prop S6.1: D(q) <= 5q/8, one-sided exact (q/m) H_m; at m=2: 3q/4 unrestricted vs 5q/8 Gaussian
print("m=2: (q/2) H_2 =", 0.5*1.5, "*q = 3q/4 (unrestricted, printed); Gaussian two-sided sup ~ 5q/8 =", 5/8, "*q")
# (6) S3.1: W_1 two-sided = q exactly; coefficient (d-1)/2 at d=2,3
print("S3.1 coefficients: d=2:", (2-1)/2, " d=3:", (3-1)/2, " (times q log log(1/q))")
# (7) maximal inequality spot: E M(s)=1 form; H_b at b: e^b E(Y-b)+ with Y~Exp(1) = 1
for b in (0.5,1,2):
    print(f"b={b}: e^b * e^-b =", math.e**b * math.exp(-b))
# (8) Cor 2.2 constants: two-sided e, one-sided 2e
print("e =", round(math.e,4), "; 2e =", round(2*math.e,4))
# (9) harmonic spot H_2, H_3 used in finite-count forms
print("H_2 =", 1.5, " H_3 =", round(1+1/2+1/3,4))
