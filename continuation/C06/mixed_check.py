"""C06 P-R computations in ramified fields, using C27's local arithmetic.
Run from C06 with PYTHONDONTWRITEBYTECODE=1.  Reads only files in C27.
"""
from pathlib import Path
import sys,os
sys.dont_write_bytecode=True
here=Path(__file__).resolve().parent
os.chdir(here.parent/'C27')
sys.path.insert(0,os.getcwd())
from tamelist import library

def pqcase(m,delta,j,r_case=False):
    env=library(m)
    a,F,pi,ze,small,span,over,valcode=[env[key] for key in ('a','F','pi','zeta','small','span','over','valcode')]
    t=a**delta
    C=1-t
    n=2*m+j
    r=2*delta+3*j-3*m
    if r_case:
        assert 2*m-delta==6 and m>=17 and j==9
        r=m+j
    else:
        assert 0<2*j+delta-2*m<delta/3 and delta/2<r<min(delta,3*m-delta,m+j)
    assert (m-j)%3 and delta%3
    G=1-(ze-1)*t if m+delta==n else 1+a**n
    assert valcode(G)[0]==n
    if n==m+delta:
        H=(t*t-1)*(1+t*ze).inv()
        Hp=(t*t-1)*(1+t*ze**2).inv()
        assert not valcode(H*(C*G).inv())[1]
        assert not valcode(Hp*G*C.inv())[1]
    L=[]
    for sigma in [1,-1]:
        for l in range(1,(delta-1)//6+1):
            if r_case and l%2:continue
            v=(1+sigma*a**l)*(1-sigma*a**l).inv()
            h,_=small(v,C**sigma)
            L.append(h)
    pivots=sorted(span(L))
    assert r not in pivots
    D,p,alpha=over(F,a,C,2*m)
    z=G-1
    q= -z.div(2*m)
    prod=D(1)
    for sigma in [1,-1]:
        cc=C**sigma
        mu=(G-cc)*G.inv()
        c3= -(mu*q*q).div(2*m)
        b=F(-1)
        for _ in range(8):
            b=b-(b+1-q*b*b+c3*b**3)*(1-2*q*b+3*c3*b*b).inv()
        assert (b+1-q*b*b+c3*b**3).val()>8*m
        u=q*b
        A=u*(u-1).inv()
        X=cc*G.inv()*A**3
        assert (X-1-G*(A-1)**3).val()>8*m
        U=pi*A*(A-1)*(1+A)**(-3)
        V=1+(ze**2*cc*G.inv()-1)*A**3*(1+A)**(-3)-3*A*(1+A)**(-2)
        prod=prod*(D(V)+alpha**sigma*U)
    b,co=valcode(prod,p,9*m)
    assert b==6*m+3*r-2*delta and co
    print("m=%d delta=%d j=%d r=%d D-grade=%d V=1±B pivots"%(m,delta,j,r,b),pivots,flush=True)
def sign_case(m):
    env=library(m)
    a,F,pi,ze,small,span,over,valcode=[env[key] for key in ('a','F','pi','zeta','small','span','over','valcode')]
    for perturbation in range(3):
        delta=2*m-2
        C=1-a**delta*(1+perturbation*a**2)
        M=[C]
        for sigma in (1,-1):
            for l in range(2,(delta-1)//6+1,2):
                V=(1+sigma*a**l)*(1-sigma*a**l).inv()
                H,_=small(V,C**sigma)
                M.append(H)
        pivots=sorted(span(M))
        assert 2*m not in pivots
    print("Sign tests at m=%d, 3 perturbations, reciprocal-pair pivots"%m,pivots)
if __name__=="__main__":
    for case in ((7,10,3),(8,11,3),(9,10,5),(10,16,3),(11,17,3),(11,17,4),(13,20,5)):
        pqcase(*case)
    pqcase(17,28,9,True)
    for m in (5,11,17):
        sign_case(m)
