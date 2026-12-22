"""Exact checks for additive.md. Run from this directory with Python 3."""
from fractions import Fraction as Q
from math import lcm
from check import X, Y, U, L, A, B, P, as_poly

# Reuse the Laurent polynomial ring with X an independent abscissa.
# Check (2) by treating h as a linear term and reducing h^2 first.
a=A**2/4
b=-9*A*B/2
c=-B*(A**3+27*B/4)
c0=-A*L/3
h2=X+a+b*U+c*U**2
assert X-h2-3*c0**2==3*A**2/4-b*U-c*U**2
assert L*(A*X/2+A**3/9+3*B/2)-3*c0*h2-c0**3==L*A*(3*X/2+a+b*U+c*U**2)+3*L*B/2
print('Formula (2) checked.')

def candidates():
    for e in range(1,6):
        for n in range(2*e,3*e+1):
            r=Q(n,e)
            if r==Q(5,2): yield (r,e)
            elif (e*min(2*r/3,Q(5,3))).denominator==1: yield (r,e)
rows=sorted(candidates())
assert rows==[(2,3),(Q(9,4),4),(Q(12,5),5),(Q(5,2),2),(Q(5,2),4),(Q(8,3),3),(3,3)]
for r,e in rows:
    if r<Q(5,2):
        q=r/3
        assert 5-3*q<min(3+q,5-q,Q(5,2)+2*q,Q(7,2),Q(13,2)-2*q,Q(13,2)-4*q)
        f=Q(7,2)-r
    else:
        f=r-Q(3,2)
        assert f<min(2,Q(5,3))
    if r in (2,3): assert e==3 and f==Q(3,2)
    else: assert f<Q(3,2) and lcm(e,2)*f%3!=0
    print('r,e,class depth',r,e,f)
changes=[(r,k) for k in (3,4,5) for n in range(-5,5)
         for r in [Q(-3*(1+n),k-2)] if Q(9,5)<r<Q(5,2)]
assert changes==[(2,5)]
print('Candidate turns:', changes)
