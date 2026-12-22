"""Rational identity tests for the exceptional binary form of determinant five."""
from math import gcd, isqrt
from fractions import Fraction as F

def values(t,i):
    t=F(t)
    H=t**3
    if i==1:
        k=(1+t)**3
        J=(3*t**2+3*t+2)/k
        R=H*J
        A=(R-1)/H+2
    elif i==2:
        k=8
        J=(9-H)/k
        R=H*J
        A=2*R+(1-R)*H
    else:
        raise ValueError()
    a=R*(A-H-2)+H
    b=H*(A-2*R)-(1-R)*R
    c=A*(H*t+2*H-2*t*R-R)+R*R*t-3*R*H+2*R*R-2*t*H+3*R*t-H
    return [v*H*k*k for v in [a,b,c]], [R,H,A]
def coeffs(i,j):
    vals=[values(t,i)[0][j] for t in range(1,30)]
    ret=[F(0)]
    for r in range(1,29):
        alpha=vals[r-1]
        for l in range(r+1,29):
            vals[l-1]=(vals[l-1]-alpha)/(l-r)
    for r in range(28,0,-1):
        alpha=vals[r-1]
        prod=[F(0)]*(len(ret)+1)
        for k,x in enumerate(ret):
            prod[k]-=r*x
            prod[k+1]+=x
        ret=prod
        ret[0]+=alpha
    while ret and ret[-1]==0:ret.pop()
    for t in range(1,40):
        assert sum(x*t**k for k,x in enumerate(ret))==values(t,i)[0][j]
    assert all(x.denominator==1 for x in ret)
    return list(map(int,ret))
def divisors(n):
    out=[]
    for i in range(1,isqrt(abs(n))+1):
        if n%i==0:out.extend([i,abs(n)//i])
    return set(out)
def roots(P):
    while P[0]==0:P=P[1:]
    for m in divisors(P[0]):
        for n in divisors(P[-1]):
            if gcd(m,n)>1:continue
            for t in [F(m,n),-F(m,n)]:
                if sum(x*t**k for k,x in enumerate(P))==0:yield t
for i in [1,2]:
    for j in range(3):
        P=coeffs(i,j)
        print(i,j,P)
        if not P:continue
        for t in sorted(roots(P)):
            if t==-1 and i==1:continue
            R,H,A=values(t,i)[1]
            print(t,'R,H,A:',R,H,A)
