"""Check the parameter and the two elementary counts for the crossed case."""
from pathlib import Path
from math import isqrt
from itertools import product

D=85
X=48*D
Y=36*D**2
assert Y*Y==X**3-432*D**3
def p_order(p):
    def add(A,B):
        if A is None:return B
        if B is None:return A
        x,y=A
        u,v=B
        if x==u and (y+v)%p==0:return None
        t=3*x*x*pow(2*y,-1,p)%p if x==u else (v-y)*pow(u-x,-1,p)%p
        z=(t*t-u-x)%p
        return z,(t*(x-z)-y)%p
    A=None
    for i in range(1,2*p+10):
        A=add(A,(X%p,Y%p))
        if A is None:return i
orders=[p_order(p) for p in (7,13,97)]
assert orders==[3,19,39]
print('orders at 7,13,97',orders)

def local(p,r):
    assert (r*r-D)%p==0
    j=15*pow(184,-1,p)%p
    return j,(2+r)*(1+j*r)*pow(9*(1-j*r),-1,p)%p
assert local(7,1)==(4,1)
p,r,Y=97,45,47
j,s=local(p,r)
assert (j,s)==(47,5)
c=8*pow(r+1,-1,p)%p
assert (Y*Y-(1-s**3)**2-4*s**3*pow(c,-3,p))%p==0
print('s mod 7,97',1,5)
# The matrix change is involutive. Check the two inclusions on direct
# coordinates with S=span(e1,e2), V=span(e1,e2,e3), R=span(e1).
for S,W,R in [(1,1,1),(1,1,0),(0,1,0)]:
    entries=[range(3) if k else [0] for k in (S,W,R)]
    L={((a+b)%3,2*(a+c)%3,2*(2*b-a+c)%3) for a,b,c in product(*entries)}
    if S:
        assert all(any((x,y,z) in L for x in range(3)) for y,z in product(range(3),repeat=2))
    else:
        assert [(x,y,z) for x,y,z in L if x==0]==[(0,0,0)]
print('first plane inclusions checked')
src=Path(__file__).with_name('ordering_split.py').read_text()
exec(compile('x='+src.split('\nx=',1)[1],'ordering_split.py at 97','exec'))
assert F==(1,-12,84,-173,8148,-112908,912673) and l==53
