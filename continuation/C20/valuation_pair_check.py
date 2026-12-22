"""Check the examples of valuation-pair.md and cube-pair.md by congruences."""
from pathlib import Path
from itertools import product
from math import isqrt
V=58810
U=2910897
D=8476779960709
assert V*V+U*U==D
assert U%3**7==0 and U%3**8
assert (D-16)==3**5*11**2*61*157*30103
p,r,Y=97,83,47
d=29407
c=2*d*pow(r+4,-1,p)%p
for l,J,N in [(2,3652958,15274008000001),
              (3,46929314,137466072000001),
              (4,4925792,137466072000001),
              (5,16381298,412398216000001),
              (6,463146032,3711583944000001),
              (7,256946924,3711583944000001)]:
    assert 0<J*J*D<N*N and N%2 and not J%2
    assert (N-J*V)%3
    # R=sqrt(D) near V has R−V divisible by 3^14
    assert (2*V*(N+J*V)+(1+3**(l-1))*U*(N-J*V))%3**(7+l)==0
    assert 2*l<15
    if l%3==0:
        assert (2*V*(N+J*V)+(1+3**(l-1))*U*(N-J*V))%3**(8+l)==0
        assert ((1+(-1-3**(l-1))**3)//(-3**l))%9==1
        print('cube gap classes at',l)
    assert (V+r)*(N+J*r)*pow(U*(N-J*r),-1,p)%p==5
    checks=[]
    for q in (11,61,157,30103):
        a=(V+4)*(N+4*J)%q;b=U*(N-4*J)%q
        assert a and (N-4*J)%q and (a**3+b**3)%q
        checks.append((q,'pole' if not b else a*pow(b,-1,q)%q))
    print('l,J,N',l,J,N,'gaps',l,15-l,'p=97 s=5; other tame readings',checks)
s=5
assert (r*r-D)%p==0 and (Y*Y-(1-s**3)**2-4*s**3*pow(c,-3,p))%p==0
src=Path('ordering_split.py').read_text()
exec(compile('x='+src.split('\nx=',1)[1],'ordering_split.py at 97','exec'))
assert F==(1,-12,84,-173,8148,-112908,912673) and l==53
