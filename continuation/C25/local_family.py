"""Explicit conductor and finite-place witnesses for the locally soluble zero example."""
from fractions import Fraction as F
from math import isqrt
import picard_check as pc
from trace_search import trace
from local_check import model, factors

S,H,R=-38,-35,43
P,r,a,b=model(S,H,R)
bad=(2,3,5,7,13,23,37,43,53)


def residue(x,p):
    return x.numerator*pow(x.denominator,-1,p)%p


def primes(limit):
    ok=bytearray([1])*(limit+1)
    for i in range(2,isqrt(limit)+1):
        if ok[i]:
            ok[i*i::i]=bytearray((limit-i*i)//i+1)
    return [i for i in range(61,limit,6) if ok[i]]


def root_candidate(l):
    c,d=residue((1-r)/P,l),residue(-1/P,l)
    # X^3 = c+d X, compute X^l mod the cubic and solve X^l-X=0.
    def multiply(U,V):
        a0,a1,a2=U
        b0,b1,b2=V
        t3=a1*b2+a2*b1;t4=a2*b2
        return ((a0*b0+c*t3)%l,(a0*b1+a1*b0+d*t3+c*t4)%l,
                (a0*b2+a1*b1+a2*b0+d*t4)%l)
    x=(0,1,0);acc=(1,0,0);k=l
    while k:
        if k&1:acc=multiply(acc,x)
        x=multiply(x,x)
        k//=2
    a0,a1,a2=acc
    a1=(a1-1)%l
    if not (a0 or a1 or a2):
        return next(x for x in range(l) if (x*x*x-d*x-c)%l==0)
    if a2:
        # Cubic reduced by X^2=g+h X.
        g,h=-a0*pow(a2,-1,l)%l,-a1*pow(a2,-1,l)%l
        a0=(g*h-c)%l;a1=(g+h*h-d)%l
    if a1:
        x=-a0*pow(a1,-1,l)%l
        if (x*x*x-d*x-c)%l==0:return x


def search(limit):
    for l in primes(limit):
        if all(pow(q,(l-1)//3,l)==1 for q in bad):
            root=root_candidate(l)
            if root is not None:
                print('conductor',l,'root',root)
                return l,root
    print('not found')


def verify(l,x):
    n,delta,t,w=trace(F(S,R),F(H,R))
    assert (n,delta,t,w)==(F(56,129),F(-5300,5547),F(962940602,27270901),F(1079,301))
    assert (a,b)==(14977,4950)==(25**3+3**3-3*25*3**2,3*25*3*22)
    assert P==F(-4448517920405000,461838967679468421)
    assert r==F(676264631,188648200)
    d=-1/(27*P)
    vals=[P,d,r*r-4*d,(r-1)**2-4*d]
    for e in [z.numerator for z in vals]+[z.denominator for z in vals]+[r.denominator]:
        for q in bad:
            while e%q==0:e//=q
        assert abs(e)==1
    for q in (163,229):
        pc.field(q)
        T=next(iter(pc.family1(pc.div(S,R),pc.div(H,R))))
        print(q,T,'b,gamma and lower block',pc.model(T))
        assert pc.model(T)[:2]==((2,0) if q==163 else (0,1))
        A,B=residue(P,q),residue(r,q)
        J=(B+(-4*A-27*A*A*B*B)*pow(27*A*A,-1,q))%q
        tests=[[w for w in range(q) if (A*w**3+w+c)%q==0]
               for c in (B,J,B-1)]
        print('H,J0,G coefficients',A,B,J,'roots',tests)
        assert list(map(len,tests))==([0,3,0] if q==163 else [3,0,3])
    assert l>53 and l%3==1 and all(l%i for i in range(2,isqrt(l)+1))
    assert all(pow(q,(l-1)//3,l)==1 for q in bad)
    A,B=residue(P,l),residue(r,l)
    assert (A*x**3+x+B-1)%l==0 and (3*A*x**2+1)%l!=0
    print('verified',l,x,A,B,(3*A*x**2+1)%l)


if __name__=='__main__':
    result=search(3200000)
    if result:
        verify(*result)
