import math
from fractions import Fraction
from scipy.stats import multivariate_normal, norm
ok=[]
def chk(name,cond): ok.append((name,bool(cond))); print(("PASS" if cond else "FAIL"),name)
# 1. qcirc identity (3.1): qcirc+(1-qcirc)*beta == q
for q,b in [(0.10,0.01),(0.05,0.02),(0.2,0.05)]:
    qc=(q-b)/(1-b); chk(f"qcirc identity q={q} b={b}", abs(qc+(1-qc)*b-q)<1e-15)
# 2. Example 4.5: FDR{wBH(W,q)} for m=2,W=(0.7,1.3),rho=-0.3, both null
rho=-0.3; cov=[[1,rho],[rho,1]]
def F(u,v):
    if u<=0 or v<=0: return 0.0
    return multivariate_normal.cdf([norm.ppf(1-u),norm.ppf(1-v)],[0,0],cov,allow_singular=False) if False else None
# P_i<=u iff Z_i>=Phi^{-1}(1-u); F(u,v)=Pr(Z1>=a,Z2>=b)=Pr(-Z1<=-a,-Z2<=-b) same corr
def Fuv(u,v):
    a,b=norm.ppf(1-u),norm.ppf(1-v)
    return multivariate_normal.cdf([-a,-b],[0,0],cov)
fdr=0.1+Fuv(0.07,0.13)-Fuv(0.035,0.13)-Fuv(0.07,0.065)
print("Example 4.5 FDR =",fdr); chk("Ex4.5 FDR>q=0.1", fdr>0.1); chk("Ex4.5 FDR~0.1005506", abs(fdr-0.1005506)<5e-4)
# routed bound in Ex 4.5
chk("Ex4.5 routed bound", 0.01*0.1006+0.99*0.0608<0.0612)
# 3. all-pairs counts
for m,d in [(20,190),(50,1225),(100,4950)]: chk(f"pairs m={m}", m*(m-1)//2==d)
# 4. Cor 4.15: (4.6) => Delta<=gamma, and closed-form upper bound dominates
import random
for d,g,b in [(5,0.05,0.01),(100,0.1,0.01),(4950,0.2,0.01),(20,0.05,0.05)]:
    NC=math.ceil(4*math.log(d/b)/(math.sqrt(1+g)-1)**2)
    tau=2*math.sqrt(math.log(1/b)/NC)+2*math.log(1/b)/NC
    Delta=tau+2*math.sqrt(math.log(d/b)/NC)+2*math.log(d/b)/NC
    chk(f"Cor4.15 Delta<=gamma d={d} g={g}", Delta<=g+1e-12)
    chk(f"Cor4.15 closed form d={d} g={g}", math.ceil(4*(1+math.sqrt(2))**2*g**-2*math.log(d/b))>=NC)
# 5. tau numeric at NC=5000,beta=0.01
tau=2*math.sqrt(math.log(100)/5000)+2*math.log(100)/5000; print("tau(5000,0.01)=",tau)
# 6. Table 1 internal: Cert-wBY FDP 0.0480<0.10, power gain over direct wBY
chk("Table1 FDP<q", 0.0480<0.10); chk("Table1 power gain", abs(0.5445-0.3734-0.1711)<1e-9)
# 7. HBN margin ratio stated outside Cor 4.20 region
chk("HBN ratio in (0,1)", 0<0.5611<1)
print(f"{sum(1 for _,c in ok if c)}/{len(ok)} pass")
