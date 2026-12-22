"""Local arithmetic check in Z[lambda], lambda^2=-3.

Enumerate truncated label pairs on both normalized charts, retaining any
non-signed configurations with the required cubic characters.  For nonzero
elements, classes are taken from exact rational integers after dividing by
the actual power of lambda, so this tests samples also at deeper gaps.
"""
from itertools import product
from collections import Counter
R=(1,0)
def minus(x,y):
    return x[0]-y[0],x[1]-y[1]
def plus(x,y):
    return x[0]+y[0],x[1]+y[1]
def times(x,y):
    a,b=x;c,d=y
    return a*c-3*b*d,a*d+b*c
def scale(x,d):
    return x[0]*d,x[1]*d
def conj(x):
    return x[0],-x[1]
def v(x):
    if x==(0,0):return 10000
    d=0
    while x[0]%3==0:
        x=x[1],-x[0]//3;d+=1
    return d
def cube(x):
    d=v(x)
    if d%3:return False
    for j in range(d):x=x[1],-x[0]//3
    return x[1]%9==0 and x[0]%9 in (1,8)
def norm(x):
    return times(x,conj(x))
def same(x,y):
    return cube(times(x,times(y,y)))
def solve(x,y,D):
    b=minus(x,D);d=minus(y,D)
    if not all(z!=(0,0) for z in (x,y,b,d)):return
    if not(same(times(x,d),times(b,y)) and same(norm(x),norm(y)) and same(norm(x),norm(b))):return
    A=times(times(x,d),D)
    if not same(A,conj(A)):return
    C=lambda z:times(z,times(D,D))
    assert same(C(x),conj(C(d))) and same(C(y),conj(C(b)))
    v0=v(D)
    n=v(minus(x,y))-v0
    vy=v(y)-v0;vb=v(b)-v0
    if n:
        if vy>0 or v(d)>v0:return "triple"
        if vy<0:
            assert vy!=-2
            if n-vy<6:
                assert (n,vy)==(3,-1)
                return "short forbidden by second digit"
        else:
            assert n>=6 and v(minus(plus(x,y),D))-v0!=2
        return "isolated"
    if vy<0:
        assert vy<=-3
        if vy==-3:assert same(C(y),conj(C(y)))
        return "distant"
    assert min(vy,vb)>=3 and vy%3==vb%3==0 and ((vy==3)==(vb==3))
    if vy==3:assert v(plus(b,conj(y)))-v0>=7
    return "close"
L=(0,1)
def power(i):
    z=R
    for j in range(i):z=times(z,L)
    return z
# denominators chosen rational to simplify conjugation
tally=Counter()
for v0 in (0,2,4):
    D=power(v0)
    for n in (0,3,6):
        for a,b in product(range(-2,3),repeat=2):
            if a%3!=1:continue
            s=(a,b)
            gap=times(times(times(s,s),s),power(n+v0))
            for c,d in product(range(-22,23),repeat=2):
                y=(c,d);x=plus(y,gap)
                z=solve(x,y,D)
                if z:tally[z]+=1
for y in (power(12),minus(R,power(12))):
    tally[solve(plus(y,power(6)),y,R)]+=1
print(tally)
assert all(z in tally for z in ("triple","short forbidden by second digit","isolated","close","distant"))
