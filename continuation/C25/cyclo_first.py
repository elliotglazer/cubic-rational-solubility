"""Search the first family with the two ordered pairs in Q(zeta_3)."""
from math import isqrt,gcd
from fractions import Fraction as F
from trace_fast import terms
from trace_search import cubert


def probe(S,H,R,Y):
    n=S**3-H**3-R**3
    v=S**3-4*(H**3+R**3)
    ah=2*n+6*S*H*H+3*S*S*H
    a1=2*n+6*S*R*R+3*S*S*R
    N=ah*a1-9*S*H*R*v
    M=3*(H*a1-R*ah)
    X=N+M*Y
    Z=N-M*Y
    K=n**3-(3*S*R*H)**3
    if not X or not Z or not K:return
    # avoid trivial gamma
    if cubert(K)**3==K:return
    for k in (0,1,2):
        z=X*Z*Z*K**k
        if cubert(z)**3==z:
            return k,F(X,Z),K


def scan(B):
    ct=0
    hits=[]
    for R in range(1,B+1):
        for H in range(-R+1,R):
            if H==0:continue
            F0=4*(H**3+R**3)
            gh=gcd(R,H)
            for S in range(-B,B+1):
                V=S*(S**3-F0)
                if V<=0:continue
                Y=isqrt(V)
                if Y**2==V and gcd(S,gh)==1:
                    ct+=1
                    out=probe(S,H,R,Y)
                    if out is not None:
                        hits.append((S,H,R,Y,out))
    print('bound',B,'candidates',ct,'hits',len(hits))
    for entry in hits[:30]:
        print(entry)
    return hits

if __name__=='__main__':
    scan(120)
