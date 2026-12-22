"""Finite ring checks for low.md §3 and positive.md §§7–9.

Calculations in Z_3[i,lambda]/lambda^8, i²=-1, lambda²=-3.
A tuple has coefficients on 1,i,lambda,i*lambda. The involution over
K=Q_3(lambda) changes the signs on i and i*lambda.
"""
from itertools import product
m=81
def a(x,y):
    return tuple((v+w)%m for v,w in zip(x,y))
def n(x):
    return tuple(-v%m for v in x)
def b(x,y):
    return a(x,n(y))
def theta(x):
    return (x[0],-x[1]%m,x[2],-x[3]%m)
def mul(x,y):
    A,B,C,D=x
    E,F,G,H=y
    return ((A*E-B*F-3*C*G+3*D*H)%m,(A*F+B*E-3*C*H-3*D*G)%m,
            (A*G-B*H+C*E-D*F)%m,(A*H+B*G+C*F+D*E)%m)
def power(x,k):
    y=one
    while k:
        if k&1:
            y=mul(y,x)
        x=mul(x,x)
        k//=2
    return y
def inv(x):
    assert v(x)==0
    return power(x,8*81-1)
def v(x):
    d=8
    for j,t in enumerate(x):
        if t:
            u=(j//2)
            while t%3==0:
                t//=3
                u+=2
            d=min(d,u)
    return d
def near(t):
    # s(s-1)=t.
    s=(0,0,0,0)
    for _ in range(8):
        s=b(mul(s,s),t)
    assert mul(s,b(s,one))==t
    return s
def log2(x):
    # logarithm truncated modulo lambda^3
    d=b(x,one)
    return b(d,mul(mul(d,d),half))
one=(1,0,0,0)
la=(0,0,1,0)
i=(0,1,0,0)
half=(41,0,0,0)
N=0
O=0
for r in product(range(3),repeat=6):
    # c=lambda^{-1} * u, u normalized to one on the residue.
    u=(1+3*r[2],3*r[3],r[0]+3*r[4],r[1]+3*r[5])
    assert v(u)==0 and mul(inv(u),u)==one
    rows=[]
    for z in (one,i):
        t=mul(la,mul(inv(u),power(z,3)))
        s=near(t)
        assert v(b(log2(b(one,s)),t))>=3
        rows.append(b(one,s))
    rational=False
    for d,e in product(range(3),repeat=2):
        y=mul(power(rows[0],d),power(rows[1],e))
        if v(b(y,one))==1 and v(b(y,theta(y)))>=3:
            rational=True
    assert rational==(r[1]==0)
    N+=1
    if rational:
        # Norm-squared gives twice the invariant component, normalized by
        # a prime-to-three power, yielding a representative over K.
        u0=mul(mul(u,theta(u)),mul(u,theta(u)))
        u0=mul(u0,inv(power((1,0,r[0],0),3)))
        assert theta(u0)==u0 and v(b(u,u0))>=2
        for z in (i,n(i)):
            s=near(mul(la,mul(inv(u),power(z,3))))
            s0=near(mul(la,mul(inv(u0),power(z,3))))
            assert v(b(s,s0))>=3
            assert v(b(s0,theta(s0)))==1
            O+=1
print('Nonunit scalar classes tested:',N)
print('Quadratic trace-zero direction comparisons:',O)

# Constants in the critical-value equations of positive.md §7.
# Cross-multiply the value and class formula algebraic equalities over Z.
from fractions import Fraction
T=0
for j in range(-30,30):
    t=Fraction(j,7)
    if t in (0,1): continue
    y=t*(4*t-3)/(2*t-1)
    t2=(2*y+3)/4-t
    assert (2*t-1)*(2*t2-1)==Fraction(-1,2)
    for r in (t,t2):
        assert 4*r*r-(2*y+3)*r+y==0
        G=r*(r-1)*(r-y)**2/(y*(y-1))
        assert G==4*r*r*(r-1)**2/((4*r-3)*(4*r-1))
        assert G*y*(y-1)*(2*r-1)**2==4*(r*(r-1))**3
        T+=1
print('Critical-value identities:',T)

# Relative depths in the two-field descent bound: inverse Herbrand function
# of the two independent cubic characters and the tame quadratic.
for upper in (2,3):
    psi=lambda r: 2*min(r,1)+6*max(0,min(r,upper)-1)+18*max(0,r-upper)
    grades={54-psi(j) for j in (0,1,2,3)}
    assert grades.isdisjoint({32,34})
    assert min(grades)==(28 if upper==2 else 40)
print('Ramification exclusions checked for both break profiles.')
