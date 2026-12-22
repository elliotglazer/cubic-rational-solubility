"""Exact local identities and finite split-line checks for C30 wild.md."""
from itertools import permutations
from fractions import Fraction as frac
from math import gcd

def add(u,v):
    return u[0]+v[0], u[1]+v[1]
def mul(u,v):
    return u[0]*v[0]-3*u[1]*v[1], u[0]*v[1]+u[1]*v[0]
def cube(u):
    return mul(u,mul(u,u))
def mod(f,q):
    return f.numerator*pow(f.denominator,-1,q)%q
def v3(z):
    assert z
    count=0
    while z%3==0:
        count+=1
        z//=3
    return count
def ord3(z):
    return v3(z.numerator)-v3(z.denominator)

ntest=nwild=0
for denominator in range(1,50):
    for numerator in range(-80,81):
        if gcd(numerator,denominator)!=1:
            continue
        t=frac(numerator,denominator)
        F=3*t**3-9*t**2-3*t+1
        G=1+9*t-9*t**2-9*t**3
        a=-9*F/G
        D=2*a*(a*a+27)
        h=(a*a-9)/(a*a+27)
        u,v=a+3,a-3
        B=D*h
        assert a*a+27==108*(1+3*t*t)**3/G**2
        assert D==9*F*(-6*(1+3*t*t)/G)**3
        assert mul((a,3),cube((3*t,-1)))==mul(mul((a,-3),(frac(-1,2),frac(1,2))),cube((3*t,1)))
        assert (ord3(a)==2)==(denominator%3!=0)
        assert (-u*u*v)*(-u*u*v+B)==(-u*v)**3
        ntest+=1
        if denominator%3:
            assert mod(F,9)==mod(G,9)==1
            assert mod(v/u,9) not in (1,8)
            kap=3**6*h/D
            if mod(kap,9) not in (1,8):
                eps=1 if mod(kap,3)==1 else -1
                assert any(mod((kap*(eps+3*s)**3-1)*D/3**6,9) in (1,8) for s in range(3))
            nwild+=1

assert pow(3,12,37)==10
assert 81*9-4*3*(-3)**3-4*(-9)**3-27*3**2+18*3*(-9)*(-3)==72**2
nline=ngrid=0
for p in [19,37,73,109,127,163,181,199,271]:
    def div(x,y):
        return x*pow(y,-1,p)%p
    def roots(a,b,c,d):
        return [x for x in range(p) if (((a*x+b)*x+c)*x+d)%p==0]
    def disc(a,b,c,d):
        return (b*b*c*c-4*a*c**3-4*b**3*d-27*a*a*d*d+18*a*b*c*d)%p
    for m in range(2,p-1):
        M=div(-9*(3*m*m+1),2)
        if not M or (M+18)%p==0:continue
        A,B,C,D=[div(-r,2*(M+18)) for r in [M*M+2*M,M*M-6*M,-12*M,36]]
        D=(D+1)%p
        if not A or not disc(A,B,C,D) or not disc(A,B,C,D-1):continue
        D2=(D+div(disc(A,B,C,D),27*A*A))%p
        if not disc(A,B,C,D2):continue
        r=roots(A,B,C,D)
        b=roots(A,B,C,D2)
        assert (len(r)==len(b)==3)==(pow(div(m+1,m-1),(p-1)//3,p)==1)
        if len(r)!=3:continue
        assert set(r).isdisjoint(b)
        grids={}
        for perm in permutations(range(3)):
            sign=sum(perm[i]>perm[j] for i in range(3) for j in range(i+1,3))%2
            s=[r[i] for i in perm]
            for k in b:
                c=[div(3*(s[i]-k),(s[i]-s[i-1])*(s[i]-s[i-2])) for i in range(3)]
                assert sum(c)%p==0 and sum(x*y for x,y in zip(c,s))%p==3
                assert (c[0]*c[1]*c[2]+A)%p==0
                grids[perm,k]=(sign,[(x%p,-x*y%p) for x,y in zip(c,s)])
        for key,(sign,line) in grids.items():
            hits=[0,0]
            for other,(sgn,line2) in grids.items():
                if key==other:continue
                rows=[(a-c,b-d) for (a,b),(c,d) in zip(line,line2)]
                if (rows[0][0]*rows[1][1]-rows[0][1]*rows[1][0])%p==0:
                    hits[sgn^sign]+=1
                    if sgn!=sign:assert key[1]==other[1]
            assert hits==[4,3]
            nline+=1
        ngrid+=1
print(ntest,"rational identities,",nwild,"wild profiles,",ngrid,"split grids,",nline,"nongrid line incidence tests passed.")
