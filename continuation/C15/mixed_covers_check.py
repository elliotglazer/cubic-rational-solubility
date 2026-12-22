"""Exact tests of the integer formulas and three-adic claims in mixed-covers.md."""
from fractions import Fraction as Q
from collections import Counter


def split(n):
    e = 0
    while n and n%3 == 0:
        n //= 3
        e += 1
    return e, n


def loc(z):
    assert z
    e, u = split(z.numerator)
    f, v = split(z.denominator)
    return e-f, u*pow(v,-1,9)%9


def cube3(z):
    e, r = loc(z)
    return e%3 == 0 and r in (1,8)


def add(P, R, A):
    if P is None:
        return R
    if R is None:
        return P
    u, v = P
    x, y = R
    if x == u:
        if y == -v:
            return None
        m = 3*A*u*u/(2*v)
    else:
        m = (y-v)/(x-u)
    w = m*m/A-u-x
    return w, m*(u-w)-v


def readings(t):
    A = -4*t*(1-t)
    P = (Q(1), 1-2*t)
    q = {}
    S = None
    for i in range(1,17):
        S = add(S, P, A)
        if S is not None and i%3:
            n = i if i%3 == 1 else -i
            q[n] = (1-S[1])/2 if n>0 else (1+S[1])/2
    return q


def check(c):
    t=(1+c)/(1-c)
    d=t**3-1
    q, reciprocal=readings(t),readings(1/t)
    for n,z in q.items():
        if z in (0,1,t**3):
            continue
        assert z*reciprocal[n] == 1
        if n==-2:
            assert z==t*((t-2)/(1-2*t))**3
        Z = (t**3-z)/(1-z)
        F = z/((1-z)*(t**3-z))
        assert F == (Z-t**3)*(Z-1)/(Z*d*d)
        assert cube3(z/t) and cube3((1-z)/(1-t))
        assert cube3(Z*F/(t*(1-t)))
        if n==1:
            assert cube3(F/c)
        elif n==-2:
            assert cube3(F*(27*c**4+90*c*c+11)/(2*c))
        e,_=loc(c)
        goal = cube3(c) if e>=0 else (n%2 and e%3==0 and cube3(c/(4*(3-n))))
        assert bool(goal) == cube3(F), (c,n,loc(c),loc(F),goal)
        yield (e,cube3(F))


if __name__=='__main__':
    cs = {Q(u)*Q(3)**e for u in (-17,-10,-7,-5,-4,-2,-1,1,2,4,5,7,10,17)
          for e in range(-6,7)}-{Q(1),Q(-1)}
    counts = Counter(test for c in cs for test in check(c))
    print('rational inputs',len(cs),'valid pairs',sum(counts.values()))
    for e in range(-6,7):
        print('v3(c)',e,'local cubes',counts[e,True],'other',counts[e,False])
