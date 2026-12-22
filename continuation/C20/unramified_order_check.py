"""Verify the two degree-two unramified ordering examples."""
from itertools import product
from math import isqrt
from pathlib import Path
def prime(n):
    return n>1 and all(n%i for i in range(2,isqrt(n)+1))
for a,b,D,f,h,J,t,lead,extra in [
        (173,110,8435653,2898,-193,16911,26,1,(7,20353)),
        (233,350,12337401493,110862,6857,14913,8,2,(13,86113))]:
    assert D==a*(4*b**3-a**3)//3==f*f+h*h
    assert D%8==5 and (4*a-b)%97==0
    assert (b-a)%9==0 and (b-a)//9*b%3==lead
    R=next(r for r in range(1,81,3) if (r*r-D)%81==0)
    assert (f+R)*(1+J*R)*pow(h*(1-J*R),-1,81)%81==t
    print('a,R mod81,s mod81',a,R,t)
    if t==8:
        assert a<b and 2*a*b>isqrt(D)+1 and 4*a*b>isqrt(D)+1+a*a and f>10*h
        # X^2=X+1 mod9. Check X^8−1 and discriminant.
        P,Q=0,1
        for _ in range(8):P,Q=(P+Q)%9,P
        assert (P,Q)==(3,4) and 5%3==2
        print('X^8 mod9 is',P,Q)
    else:
        assert t==26 and a>b
    m=abs(a**3-b**3)
    for q in (2,3,*extra):
        assert prime(q)
        while m%q==0:m//=q
    assert m==1
    for q in extra:
        r=a*a%q
        A=(f+r)*(1+J*r)%q; B=h*(1-J*r)%q
        assert (A**3+B**3)%q
        print('tame p,s',q,A*pow(B,-1,q)%q if B else 'pole')
    R=84*a*b%97
    assert (R*R-D)%97==0
    assert (f+R)*(1+J*R)*pow(h*(1-J*R),-1,97)%97==5
    print('97 R,s',R,5)
p,r,Y,s=97,83,47,5
c=2*pow(84+pow(4,-1,p),-1,p)%p
assert (Y*Y-(1-s**3)**2-4*s**3*pow(c,-3,p))%p==0
src=Path('ordering_split.py').read_text()
exec(compile('x='+src.split('\nx=',1)[1],'ordering_split.py at 97','exec'))
assert F==(1,-12,84,-173,8148,-112908,912673) and l==53
