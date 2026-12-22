"""Check the three-adic and tame congruences for cyclotomic-unramified.md."""
from itertools import product
from pathlib import Path
from math import isqrt
D=85
assert 1+3*D==4*4**3 and 6**2+7**2==D
assert 4**3-1==9*7
R=1;m=3
while m<3**8:
    R=next(r for r in (R,R+m,R+2*m) if (r*r-D)%(m*3)==0)
    m*=3
assert (R-1-6)%9==0
for t,B,ell in [(3,43881,3),(9,50865,4),(1,59013,2),(4,65124,2),(7,8379,2)]:
    assert B*B>D and (B-1)%7 and (B-R)%3
    s=-1+3*t
    assert ((6+R)*(B+R)-7*s*(B-R))%3**6==0
    assert (1+s**3)%3**ell==0 and (1+s**3)%3**(ell+1)
    p,r,Y=97,45,47
    assert (r*r-D)%p==0
    assert (6+r)*(B+r)*pow(7*(B-r),-1,p)%p==5
    print('B',B,'s mod 729',s,'ell',ell,'grade delta-1',2*ell-3,'97 R,s',r,5,'7 s',0)
s=5
c=8*pow(r+1,-1,p)%p
assert (Y*Y-(1-s**3)**2-4*s**3*pow(c,-3,p))%p==0
src=Path('ordering_split.py').read_text()
exec(compile('x='+src.split('\nx=',1)[1],'ordering_split.py at 97','exec'))
assert F==(1,-12,84,-173,8148,-112908,912673) and l==53
