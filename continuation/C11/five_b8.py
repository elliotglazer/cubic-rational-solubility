from five_b7 import K,quintic,ip,valK,transZ1
from five_pen import PEN
from five_disc import *
from functools import lru_cache
@lru_cache(None)
def UB(rho):
    X=[quintic(K(*rho),s) for s in range(2,13)]
    M=[[[x.integer() for x in ip(w,2)] for w in zip(*r)] for r in zip(*X)]
    return M
def prime_z(p):
    z=next(t for t in range(2,p) if (t*t+t+1)%p==0);return z
def form(kind,p):
    if kind=='A':return [PEN[0],[scale(h,2,p) for h in PEN[1]],PEN[2]]
    rho={'B':(1,0),'C':(0,1),'D':(-1,-1)}[kind]
    z=prime_z(p)
    return [[trim([(a.a+a.b*z)%p for a in g]) for g in q] for q in UB(rho)]
def project(M,kind,a,b,c,p):
    if kind=='A':
        g=mul([a,b],[-1,1],p)
        h=mul([-a,c],[1,1],p)
    else:g=[0,a];h=[b,c]
    r0=mul(g,g,p);r1=mul(g,h,p);r2=mul(h,h,p)
    return [add(add(mul(f,r0,p),mul(u,r1,p),p),mul(v,r2,p),p) for f,u,v in zip(*M)]
def trial(p=1009):
    for k in 'ABC':
        M=form(k,p)
        A=[]
        for q in [(1,2,3),(1,0,0),(0,1,2),(0,0,1),(0,1,0),(1,1,-1),(1,1,1),(1,0,1)]:
            Q=project(M,k,*q,p)
            d=discr(Q,p);A=gcd(A,d,p)
            print(k,q,end=' ');describe(Q,p)
        print('common',len(A)-1,extract(A,p))
if __name__=='__main__':trial()
