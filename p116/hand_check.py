"""Paper 111 house check — numeric joints of Tuan & Hiep (arXiv:2611.36890v1),
recomputed from the definitions the paper prints."""
import math
from math import sqrt, log, exp, erf
Phi = lambda x: 0.5*(1+erf(x/sqrt(2)))
# (1) recovery base q = sqrt(s/(s+2)); s=2 -> 1/sqrt(2); Ex 4.7 m=64 bracket [0.6661, 0.7294]
for s in (0.5,1,2,8):
    print(f"s={s}: q=sqrt(s/(s+2))={sqrt(s/(s+2)):.4f}")
print("s=2: 1/sqrt2 =", round(1/sqrt(2),4), "; printed bracket 0.6661 <= q <= 0.7294:", 0.6661 <= 1/sqrt(2) <= 0.7294)
# (2) Prop 4.9 R at s=2 (v=1): R^2 = sqrt((2+v)^2+4)-2 over v = sqrt(13)-2
R2 = sqrt((2+1)**2+4)-2; R = sqrt(R2)
print("R^2 =", round(R2,4), "R =", round(R,4), "1/R =", round(1/R,4), "-> printed base 0.789:", round(1/R,3)==0.789)
print("bound at s=B=2, N=63: B*R^-64 =", f"{2*R**-64:.3e}", "-> printed 'below 5.27e-7':", 2*R**-64 < 5.27e-7)
# (3) Prop 8.4 leak variance v* = (164+16)/2
print("v* =", (164+16)/2, "== printed 90")
# (4) rational taper p at v*=90: least odd p with 2^p >= 8*90+1=721
p=1
while 2**p < 721 or p%2==0: p+=1
print("p(v*=90) =", p, "== printed 11")
# (5) Remark 9.2 exponent C at v*=90, p=11: J=2^(p+1)(48 p v* +7); G=J*lg(48(v*+1)); C=128 G
def lg(y):
    j=0
    while 2**j < y: j+=1
    return j
J = 2**(11+1)*(48*11*90+7); G = J*lg(48*91); C = 128*G
print("J =", J, "lg(4368) =", lg(4368), "G =", G, "C =", C, "== printed 323931865088:", C==323931865088)
# floor at v'=8, p=7
J8 = 2**8*(48*7*8+7); G8 = J8*lg(48*9); C8 = 128*G8
print("v'=8: p=7, C =", C8, "-> printed 7.9e8:", round(C8/1e8,1)==7.9)
# (6) diagonal Mehler identity at d=1, b=0.5, y=0.7: sum b^n h_n(y)^2 = (1-b^2)^-1/2 exp(b y^2/(1+b))
def He(n,x):
    if n==0: return 1.0
    if n==1: return x
    a,b_ = 1.0,x
    for k in range(1,n): a,b_ = b_, x*b_-k*a
    return b_
b,y = 0.5,0.7
ssum = sum(b**n * (He(n,y)/sqrt(math.factorial(n)))**2 for n in range(60))
rhs = (1-b*b)**-0.5 * exp(b*y*y/(1+b))
print("Mehler d=1,b=0.5,y=0.7: series =", round(ssum,6), "closed =", round(rhs,6), "agree:", abs(ssum-rhs)<1e-9)
# (7) Cor 4.8 gamma at t=1: log(1+1/s)/(2 log(1+t/s)); s=2 -> 1/2 (paper §1.3: gamma=1/2)
print("gamma(s=2,t=1) =", log(1+1/2)/(2*log(1+1/2)), "== printed 1/2")
print("gamma(s=2,t=2) =", round(log(1.5)/(2*log(2)),4), "-> paper §4.2: t=2 gives gamma>1/4 for every s:", log(1.5)/(2*log(2))>0.25)
# (8) Ex 3.2 leak lambda = Phi(-sqrt(N)): N=4 -> 2.3e-2, N=8 -> 2.3e-3, N=16 -> 3.2e-5, N=32 -> 7.7e-9
for N,pr in ((4,2.3e-2),(8,2.3e-3),(16,3.2e-5),(32,7.7e-9)):
    print(f"N={N}: Phi(-sqrt(N)) = {Phi(-sqrt(N)):.3g} vs printed {pr:g}")
# (9) §12.1 foreign-assignment exact probability at D=4: Phi(-(D^2-4)/(2 sqrt(2(D^2+4))))
for D,pr in ((4,0.17139),(6,0.03682),(8,0.005049),(10,0.000437)):
    v = Phi(-(D*D-4)/(2*sqrt(2*(D*D+4))))
    print(f"D={D}: exact = {v:.5f} vs printed {pr}")
# (10) Thm 3.1(b) witness coefficient at s=1.5: c_N^2 >= s^N/(e sqrt(N)) spot at N=10 (B>=2 form)
print("Thm 3.1 spot (s=1.5,N=10): s^N/(e sqrt(N)) =", round(1.5**10/(math.e*sqrt(10)),4))
