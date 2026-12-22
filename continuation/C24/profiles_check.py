"""Numerical consistency and small finite local algebra in c24profiles.tex.
These checks concern the arithmetic of the profiles, not the global theorems.
"""
from itertools import product
from fractions import Fraction
from dataclasses import dataclass

@dataclass(frozen=True)
class Profile:
    N: int
    k1: int
    k2: int
    kF: int
    l: int=0
    def __add__(p,q):
        return Profile(*(x+y for x,y in zip(vars(p).values(),vars(q).values())))
    def __rmul__(p,a):
        return Profile(*(a*x for x in vars(p).values()))
    def check(p,a1,a2,b1,b2,r):
        h=p.k1+a1-b1
        r2=h-p.l-1
        assert p.N%3!=0 and p.N%2==0
        assert 0<=2*r2<=p.N
        assert p.k1-h==b1-a1
        assert p.k2-h==b2-a2
        assert p.kF-2*h==3-2*r
        return p.N-2*r2

def index_tests():
    # The four tame tuples have degree zero here. These copies are allocated
    # within the degree prescribed independently at three.
    neg=Profile(0,1,1,1)
    pos=Profile(0,1,0,2)
    split=Profile(0,1,1,2,1)
    T1=Profile(27,13,13,26)
    Tp=Profile(27,15,15,29)
    Tp2=Profile(27,14,14,29)
    C=Profile(3,1,2,2)
    W2=Profile(2,2,2,3)
    W4=Profile(2,2,1,4)
    base=[
        (Profile(1,1,2,2),1,1),
        (Profile(1,2,1,1),3,1),
        (C+2*W2,1,1),
        (C+2*W4,3,1),
        (Profile(1,0,0,0)+3*pos+neg,5,1),
        (2*Profile(1,1,1,1)+3*Profile(1,1,0,2),5,2)
    ]
    mixed=other=valuation_one=0
    for z,m2,cap in base:
        for r,n,extra in product(range(cap+1),(6,60,75),(0,1,1000)):
            target=5-2*r-(z.kF-2*z.k1)
            p=z+extra*split+(n+max(0,-target))*Tp+(n+max(0,target))*Tp2
            if p.N%2:
                p+=T1
            while p.N<2*(p.k1-p.l):
                p+=2*T1
            p.check(3,m2,2,1,r)
            mixed+=1
    for a1,a2,b1,b2 in ((2,1,2,1),(1,1,3,3),(2,2,2,2)):
        for r,n,extra in product((0,1),(6,60,75),(0,1,1000)):
            target=3-2*r+2*(a1-b1)
            p=Profile(2,0,0,0)+extra*split+(n+max(0,-target))*Tp+(n+max(0,target))*Tp2
            if p.N%2:
                p+=T1
            while p.N<2*(p.k1-p.l+a1-b1-1):
                p+=2*T1
            p.check(a1,a2,b1,b2,r)
            other+=1
    rational9=Profile(1,1,1,3)
    C2=Profile(2,0,0,3)
    C3f=lambda f:Profile(3*f,f+1,f+1,3*f+1)
    P=Profile(12,7,7,14,1)
    for j,extra in product((60,75,120,201,247),(0,1,1000)):
        x=j*P+extra*split
        for r in (0,1):
            p=x+pos+(neg if r==0 else 0*neg)+(2-r)*C2
            assert p.check(3,3,2,1,r)==0
            p=x+rational9+C3f(3-2*r)
            assert p.check(2,1,2,1,r)==2-2*r
            valuation_one+=2
        p=x+rational9+C3f(3)
        assert p.check(2,2,2,2,0)==2
        p=x+Profile(3,3,3,5)+C3f(1)+Profile(2,2,2,4)
        assert p.check(1,1,3,3,0)==0
        valuation_one+=2
        assert 2*(5*j+(j+1)//2)+4+2<12*j+2
        assert 5*j+3*j-7*j>30
    print(f'Even-degree index checks: {mixed} mixed, {other} fixed, {valuation_one} valuation one')

def incidences():
    q=lambda i:Fraction(3)**i
    C=30
    for r in range(3):
        p=(q(r)/2+2*q(-C))/((q(r+1)-1)/2)+2*q(-C)
        if r==2:
            p+=(48+81)*q(r-C)
        if r:
            p+=81*q(r*r-C)
        p+=q(-C)/2+Fraction(1,6)
        assert p<1
        print(f'Failure bound for fixed rank {r} = {p} < 1')

def verify_graph_factors():
    # On a 2-plane complemented by a uniform graph on a 2-plane,
    # enumerate all ordered one- and two-row restrictions.
    graphs=list(product(range(3),repeat=4))
    rows=graphs[1:]
    good={}
    for row in rows:
        a,b,c,d=row
        good[row]=set(m for m in graphs if
                     (a*m[0]+b*m[1]+c)%3==0 and
                     (a*m[2]+b*m[3]+d)%3==0)
        assert len(good[row]) in (0,9)
    n=0
    for x,y in product(rows,repeat=2):
        if x==y or all((a+b)%3==0 for a,b in zip(x,y)):
            continue
        assert len(good[x]&good[y]) in (0,1)
        n+=1
    print('Independent row pairs over the 81 graphs:',n)

if __name__=='__main__':
    index_tests()
    incidences()
    verify_graph_factors()
