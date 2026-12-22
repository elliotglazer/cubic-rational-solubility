"""Residue and factorization checks for ramified-sign.md §4."""
from math import gcd, isqrt

def factor(n):
    out={}
    for p in range(2,isqrt(n)+1):
        if p*p>n: break
        while n%p==0:
            out[p]=out.get(p,0)+1
            n//=p
    if n>1: out[n]=1
    return out

def residues(A,B,r,M):
    assert (r*r-229)%M==0
    s=-(15+r)*(B+A*r)*pow(2*(B-A*r),-1,M)%M
    c=24*pow(r+9,-1,M)%M
    b=(r-9)*pow(r+9,-1,M)%M
    return s,c,b

for m,A,B in [(1,-554,5),(2,103,17)]:
    assert gcd(A,B)==1 and (A-B)%43==0
    print('m,j',m,A,B)
    for M,r in [(27,16),(121,80),(37,9),(43,10)]:
        s,c,b=residues(A,B,r,M)
        Y2=((1-s**3)**2+4*s**3*pow(c,-3,M))%M if M!=27 else None
        print('M,r,s,c,b,1+s³,Y²',M,r,s,c,b,(1+s**3)%M,Y2)
        if M==27:
            assert s%3**m==0 and s%3**(m+1)
            if m==1: assert (s-c)%9==0
        if M==121:
            assert Y2%11==0 and Y2
        if M==37:
            assert b==0 and (1+s**3)%37
        if M==43:
            assert (s,c,b)==(32,42,34)
    n=abs(B*B-229*A*A)
    fs=factor(n)
    assert all(p in [2,3] or p%3==1 for p in fs)
    print('norm support',n,fs)
    # At the positive real embedding s is positive, c is between 0 and 1.
    assert B*B<229*A*A
print('Checks passed')
from fractions import Fraction as Q
A=B=1
X=-Q(B*B+229*A*A+30*A*B,B*B-229*A*A)
R=229*X**3-3*X+Q(4*(229+243),24**3)
assert R==Q(996493801,2963088)
assert factor(R.numerator)=={1237:1,805573:1}
assert factor(R.denominator)=={2:4,3:3,19:3}
assert factor(abs(B*B-229*A*A))=={2:2,3:1,19:1}
s,c,b=residues(A,B,-16,27)
assert s==21 and c==12
s,c,b=residues(A,B,9,37)
assert (s,c,b)==(15,26,0) and (1+s**3)%37==9
print('No automatic donor for j=1',R,factor(R.numerator),factor(R.denominator))
