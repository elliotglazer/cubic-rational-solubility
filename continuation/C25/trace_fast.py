"""Projective reduced-height search using exact integer and radical calculations."""
from fractions import Fraction as F
from math import gcd, isqrt
from trace_search import cubert, trace

def terms(S,H,R):
    n=S**3-R**3-H**3
    v=S**3-4*(R**3+H**3)
    Q=S*v
    ah=2*n+6*S*H*H+3*S*S*H
    a1=2*n+6*S*R*R+3*S*S*R
    N=ah*a1-9*S*H*R*v
    M=3*(H*a1-R*ah)
    return N,M,Q

def fastsearch(bound):
    count=filtered=thits=0
    hits=[]
    cubemods=[(p,{pow(j,3,p) for j in range(p)}) for p in (7,9,13,19,31,37)]
    for R in range(1,bound+1):
        for H in range(-R+1,R):
            if not H:continue
            gh=gcd(R,H)
            for S in range(-bound,bound+1):
                if S==0 or gcd(gh,S)>1:continue
                N,M,Q=terms(S,H,R)
                if Q<=0 or N*M==0 or isqrt(Q)**2==Q:continue
                a=N*N; b=M*M*Q
                den=abs(a-b)
                if den==0:continue
                count+=1
                den//=gcd(den,2*(a+b))
                if any(den%p not in cubes for p,cubes in cubemods):continue
                filtered+=1
                if cubert(den)**3!=den:continue
                thits+=1
                hit=trace(F(S,R),F(H,R))
                if hit:
                    hits.append((S,H,R,hit))
    print('height bound',bound,'real quadratic candidates',count,
          'modular survivors',filtered,'cube denominators',thits,'hits',len(hits))
    for entry in hits[:40]:
        print(entry)
    return hits

if __name__=='__main__':
    fastsearch(110)
