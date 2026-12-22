"""Finite checks for §§9–11 of C09/additive.tex; assumes the local tables."""
from fractions import Fraction
from itertools import product

def plus(*blocks):
    return tuple(map(sum, zip(*blocks)))

def copies(n, block):
    return tuple(n*x for x in block)

# Blocks contain N, k1-l, k2-l, kF-2l. Split tame copies cost zero.
pi, pi2, trivial = (27,15,15,29), (27,14,14,29), (27,13,13,26)
C = (3,1,2,2)
P = (12,6,6,12)
Iplus, Iminus = (0,1,0,2), (0,1,1,1)
def check(block, r2, goal):
    n,u,v,w = block
    assert n % 2 == 0 and n % 3 and 0 <= 2*r2 <= n
    h = 1+r2
    assert (u-h, v-h, w-2*h) == goal, (block, r2, goal)

def padded(base, r, goal):
    # Both signs of the degree-27 imbalance and parity padding.
    c = base[3]-2*base[1]
    excess = goal[2]-2*goal[0]-c
    B = plus(base, copies(60+max(-excess,0),pi),
             copies(60+max(excess,0),pi2))
    for pad in range(0, 500):
        T = plus(B, copies(pad,trivial))
        r2 = T[1]-goal[0]-1
        if T[0] % 2 == 0 and 0 <= 2*r2 <= T[0]:
            check(T,r2,goal)
            return
    raise AssertionError((base,r))

def schedules():
    n = 0
    mixed = [
        ((1,1,2,2),1), ((1,2,1,1),3),
        (plus(C,copies(2,(2,2,2,3))),1),
        (plus(C,copies(2,(2,2,1,4))),3),
        (plus((1,0,0,0),copies(3,Iplus),Iminus),5),
        (plus(copies(2,(1,1,1,1)),copies(3,(1,1,0,2))),5)]
    for i,(base,m) in enumerate(mixed):
        for r in range(3 if i==5 else 2):
            padded(base,r,(-1,1-m,3-2*r))
            n += 1
    for r in (0,1):
        for e in (0,2):
            padded((2,0,0,0),r,(e,e,3-2*r))
            n += 1
    for J in (100,101):
        for r in (0,1):
            b = plus(copies(J,P),copies(2-r,(2,0,0,3)),
                     Iplus,copies(1-r,Iminus))
            check(b,b[0]//2,(-1,-2,3-2*r))
            f = 3-2*r
            b = plus(copies(J,P),(1,1,1,3),(3*f,f+1,f+1,3*f+1))
            check(b,b[1]-1,(0,0,3-2*r))
            n += 2
        b = plus(copies(J,P),(3,3,3,5),(3,2,2,4),(2,2,2,4))
        check(b,b[0]//2,(2,2,3))
        n += 1
    return n

def witness():
    def comm(x,y):
        def wedge(i,j):
            return x[i]*y[j]-x[j]*y[i]
        return tuple(z%3 for z in
              (wedge(1,2)+wedge(0,3)+wedge(2,0),wedge(1,2),
               wedge(1,2)-wedge(0,2),wedge(0,3)))
    assert comm((1,1,0,0),(0,0,1,0)) == (0,1,0,0)
    assert comm((1,0,0,0),(0,0,1,1)) == (0,0,2,1)
    field = range(3)
    n = 0
    for a,b,c,d,e,g,k in product(field,field,field,field,field,(1,-1),(1,-1)):
        # θ witness offset with same or opposite sign as the first elliptic.
        # The second parameter has independent nonzero coefficient on M.
        assert any((e+u)%3 and (a+g*u)%3 and
                   ((a+g*u)*(d+k*v)-b*c)%3
                   for u,v in product(field,repeat=2))
        n += 1
    for a,b,A,K,T,H,S,k in product(*([field]*7+[(1,-1)])):
        # b_F - L, abbreviating a common bilinear symbol.
        before = -(A-K)*a+(k*(A+S)-T)*b-(A-H)*(-a+k*b)
        after = (K-H)*a+(k*S+k*H-T)*b
        assert (before-after)%3 == 0
        n += 1
    return n

def incidence():
    costs = []
    eps = Fraction(1,3**30)
    for r in range(3):
        bad = (Fraction(3**r,2)+2*eps)/Fraction(3**(r+1)-1,2)
        bad += 2*eps+eps/2+Fraction(1,6)
        if r == 2:
            bad += (48+81)*3**r*eps
        if r:
            bad += 81*3**(r*r)*eps
        assert bad < 1
        costs.append(float(bad))
    return costs

if __name__ == '__main__':
    print('profile index checks', schedules())
    print('witness and mixed-row checks', witness())
    print('upper bounds, r=0,1,2', incidence())
