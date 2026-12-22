"""Elementary exact tests supporting long.md §§2,4 and positive.md §§2,4.

The arithmetic below takes place in Q[pi]/(pi^6+3) with pi^3=lambda.
Valuations are in pi-units. No digit truncation or symbolic packages.
"""
from itertools import product, combinations_with_replacement
from random import Random

def add(a,b):
    return tuple(x+y for x,y in zip(a,b))
def sub(a,b):
    return tuple(x-y for x,y in zip(a,b))
def mul(a,b):
    c=[0]*6
    for i,x in enumerate(a):
        for j,y in enumerate(b):
            c[(i+j)%6]+=x*y*(1 if i+j<6 else -3)
    return tuple(c)
def val(x):
    a=999
    for i,c in enumerate(x):
        if c:
            while c%3==0:
                c//=3
                i+=6
            a=min(a,i)
    return a
def pi(n,c=1):
    return tuple(c*(-3)**(n//6) if i==n%6 else 0 for i in range(6))
one=pi(0)
two=pi(0,2)
z12=[sub(pi(3,c),one) for c in (1,-1)]  # twice zeta and zeta^2
rng=Random(23818)
total=0
for h in range(1,8):
    for c1,c2,c3,c4 in product(range(3),repeat=4):
        a=add(pi(3,c1),pi(4,c2))
        b=add(pi(6,c3),pi(7,c4))
        t1=add(one,a)
        t2=add(sub(one,a),b)
        assert val(sub(mul(t1,t2),one))>=6
        # xi = r / pi^h
        r=add(pi(0,1+rng.randrange(2)),pi(1,rng.randrange(-2,3)))
        def ratio_factors(t):
            return [sub(mul(two,pi(h)),mul(z,mul(t,r))) for z in z12]
        u,v=ratio_factors(one)
        u1,v1=ratio_factors(t1)
        u2,v2=ratio_factors(t2)
        assert val(u)==val(v)==0
        assert val(sub(mul(u1,u2),mul(u,u)))>=6
        assert val(sub(mul(v1,v2),mul(v,v)))>=6
        d=sub(mul(mul(u1,u2),mul(v,v)),mul(mul(v1,v2),mul(u,u)))
        assert val(d)>=9+h
        total+=1
print("Paired root ratio tests over the exact local field:",total)

# Weighted intracluster reversal relations and crossed denominator identities.
n=0
for m in ((1,1,-1),(1,1,1,1)):
    for c,l,d in product(range(3),repeat=3):
        e=(-(c-l)**2-d)%3
        h=sum(w*w*2*c*c for w in m)
        for i in range(len(m)):
            for j in range(i+1,len(m)):
                h+=m[i]*m[j]*(-d-e+2*c*l-l*l)
        assert (h-2*c*c)%3==0
        n+=1
    for c,l in product(range(3),repeat=2):
        L=[sum((i-j)*(c-(i+j)*l) for j in range(3) if i!=j)%3 for i in range(3)]
        assert len(set(L))==1
        n+=1
print("Weighted reversals and contracted Galois identities:",n)

def F(x):
    return int(x==0)-int(x<0)

for a,b in product(range(-12,13),repeat=2):
    eq=(F(a)-F(b)-F(b-a)+1)%3==0
    f=(F(a)+F(b)-2)%3
    assert (eq and f!=0)==(a==b and a!=0)
    assert (eq and f==0)==((a==b==0) or a*b<0)
print("Ordinary height comparisons:",25**2)
patterns=set()
for data in combinations_with_replacement(range(4),4):
    if min(data)!=0 or set(data)!=set(range(max(data)+1)):
        continue
    row=[sum(F(y-x)-1 for y in data)%3 for x in data]
    if sorted(row)==[1,1,2,2]:
        assert data==(0,0,1,1)
    if row==[0]*4:
        assert data in [(0,0,0,0),(0,1,1,2)]
    patterns.add(data)
print("Six-label ordered equality patterns:",len(patterns))

# Split middle projectors of the four-dimensional residual space in positive.md.
def B(x,y):
    return (-x[0]*y[0]+x[1]*y[1]+x[2]*y[3]+x[3]*y[2])%3
V=(0,0,0,1)
n=0
for y in product(range(3),repeat=4):
    if B(y,y)!=2 or B(y,V)!=0:
        continue
    sy=tuple(([y[0]]+[-a%3 for a in y[1:]]))
    if sy not in (y,tuple(-a%3 for a in y)):
        continue
    assert all(a==0 for a in y[1:])
    n+=1
assert n==2
print("Sign-stable negative unit vectors perpendicular to V:",n)
