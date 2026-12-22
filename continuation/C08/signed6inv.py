"""Exact invariant sextic character check. Standard Python with signed_pure.py."""
from signed_pure import *
from itertools import product
from collections import Counter

s=[0,1]
def even(*a):return trim([n%p for m in a for n in (m,0)])
def sq(a):return mul(a,a)
def cb(a):return prod(a,a,a)
def frac(a,j):return scale(a,pow(j,-1,p))
def sum_poly(*aa):
    a=[]
    for b in aa:a=add(a,b)
    return a
b=even(1,3);k=even(3,9,24);D=even(1,-1)
ell=even(1,14,57);g=even(3,27,27)
assert prod(cb(D),g)==sub(prod(sq(b),even(12,0,72,-3)),sq(k))

def param(h,point):
    if h==5:
        V=trim([point[0]])
        U1=add(frac(mul(ell,V),4),prod(b,D,trim(point[1:])))
    elif h==7:
        V=trim(point[:3])
        tail=trim([(-17*pow(4,-1,p)*point[0])%p,point[3]])
        U1=add(frac(mul(ell,V),4),prod(b,D,sq(s),tail))
    else:raise ValueError(h)
    assert U1 and degree(U1)<=h
    return V,U1

def quadratic(h,V,U1):
    U0=prod(sq(b),V)
    # U0+U1 j with j=x^3-1, Taylor expansion at 1, G=4b²+4kj+G2 j²+4D³ j³
    c0=scale(mul(b,U0),2)
    c1=mul(b,add(mul(k,V),scale(U1,2)))
    c2=quo(add(frac(prod(cb(D),g,V),4),mul(k,U1)),b)
    if h==7:
        assert not div(sub(c0,sub(c1,c2)),cb(s))[1]
    G2=even(12,0,72,-3);G3=scale(cb(D),4)
    q0=scale(mul(c1,c2),2)
    q0=sub(q0,sum_poly(prod(G3,sq(U0)),scale(prod(G2,U0,U1),2),scale(prod(k,sq(U1)),4)))
    q1=sub(sq(c2),add(prod(G2,sq(U1)),scale(prod(G3,U0,U1),2)))
    q0,q1=[quo(a,cb(D)) for a in (q0,q1)]
    q2=scale(sq(U1),-4)
    # Independent check by evaluating at the three x^3-1 values 1,2,3.
    for J in (1,2,3):
        X=1+J
        G=add(prod(sq(s),sq(sub(sq(s),scale(even(2,1),3*X)))),scale(cb(D),4*X**3))
        left=sub(sq(sum_poly(c0,scale(c1,J),scale(c2,J*J))),prod(G,sq(add(U0,scale(U1,J)))))
        right=scale(mul(cb(D),sum_poly(q0,scale(q1,J),scale(q2,J*J))),J**3)
        assert left==right
    return q2,q1,q0

def ram(a,n):
    assert a and degree(a)<13**2
    def count(a):
        if len(a)<=1:return 0
        d=dep(a)
        if not d:return count(a[::13])
        g=gcd(a,d)
        if len(g)==1:return degree(a)
        r=radical(a)
        u=a[:]
        for j in range(n-1):
            u=quo(u,r)
            r=gcd(u,r)
        # roots of order >=n cost zero after removing n, orders 1..n-1 cost one.
        return degree(radical(a))-degree(r)+count(quo(u,r))
    return count(a)+int(degree(a)%n!=0)

def ram2(a,n):
    # Distinct-root multiplicities by first successive nonzero Hasse derivative.
    # Compute the squarefree support by gcd with s^(13^i)-s, i=1,...,degree.
    from math import comb
    a=monic(a)
    if not degree(a):return 0
    rem=a[:]
    var=s[:]
    base=o[:]
    for i in range(1,degree(a)+1):
        var=div(trim([z for m in var for z in ([m]+[0]*12)]),a)[1]
        g=gcd(rem,sub(var,s))
        if len(g)>1:
            base=mul(base,g)
            while len(g)>1:
                rem=quo(rem,g)
                g=gcd(g,rem)
        if len(rem)<=1:break
    assert len(rem)==1
    out=int(degree(a)%n!=0)
    for j in range(1,degree(a)+1):
        b=trim([m*comb(i,j)%p for i,m in enumerate(a) if i>=j])
        g=gcd(base,b)
        if j%n:out+=degree(base)-degree(g)
        base=g
        if len(base)<=1:break
    assert len(base)==1
    return out

def check(h):
    c=Counter(); cn=Counter()
    survivors=[]
    n=3 if h==5 else 4
    for m in range(n):
        for rest in product(range(p),repeat=n-m-1):
            t=[0]*m+[1]+list(rest)
            V,U1=param(h,t)
            q2,q1,q0=quadratic(h,V,U1)
            disc=sub(sq(q1),scale(mul(q2,q0),4))
            r2=ram(disc,2) if disc else -1
            assert disc and r2==ram2(disc,2)
            c[r2]+=1
            if r2>4:continue
            norm=sub(add(q2,q0),q1)
            r3=ram(prod(norm,sq(q2)),3) if norm else -1
            assert norm and r3==ram2(prod(norm,sq(q2)),3)
            cn[(r2,r3)]+=1
            if r3>3 or r2==4 and r3>0:continue
            survivors.append((t,r2,r3,V,U1))
    print('degree',h,'tested',sum(c.values()),'ramification counts',dict(sorted(c.items())))
    print('pairs after quadratic test',dict(sorted(cn.items())))
    print('survivors',len(survivors))
    assert not survivors
    for a in survivors[:30]:print(a)
if __name__=='__main__':
    check(5);check(7)
