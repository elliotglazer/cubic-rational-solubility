"""Verify all three nonsplit quadratic orderings in nonsplit-cube.md."""
from itertools import product
from math import isqrt
from pathlib import Path
def prime(p):
    return p>1 and all(p%q for q in range(2,isqrt(p)+1))
def verify(a,b,d,f,g,L,u,k,ell,lead,J,N,tame):
    # w=a/b, z=L*sqrt(d)/u, s=(f+sqrt(d))/g * (N+J*sqrt(d))/(N-J*sqrt(d))
    assert a**3*u**2+3*a*b**2*L**2*d==4*b**3*u**2
    assert f*f+g*g==d and d%8==5 and b%3 and u%3
    assert (b-a)%3**k==0 and (b-a)//3**k*b%3==lead
    # z−w near zero has the same mod-3 leading class as 2(1−w).
    t=2*ell-3*k
    assert t>3
    r=1;m=3
    while m<3**(ell+8):
        r=next(j for j in (r,r+m,r+2*m) if (j*j-d)%(m*3)==0)
        m*=3
    assert (r*L-u)%3==0
    assert (r*L*b-u*a)%(3**(k+1))==(2*lead*u*b*3**k)%(3**(k+1))
    h=g*(N-J*r)
    e=0
    while h%3==0:h//=3;e+=1
    assert e<=7 and ((f+r)*(N+J*r)-(-1+3**(ell-1))*g*(N-J*r))%3**(e+ell)==0
    assert (N*N>J*J*d and g>0) or (a>b)
    print('w',a,b,'k,ell,lead,t',k,ell,lead,t)
    # Exclude all possible tame primes dividing b=(z−w)/(z+w).
    x=abs(b**3-a**3)
    for q in (2,3,*tame):
        assert prime(q)
        while x%q==0:x//=q
    assert x==1
    for q in tame:
        R=u*a*pow(L*b,-1,q)%q
        assert (R*R-d)%q==0
        A=(f+R)*(N+J*R)%q;B=g*(N-J*R)%q
        assert (A**3+B**3)%q
        print('tame q, s',q, A*pow(B,-1,q)%q if B else 'pole')
    p=97;R=84*u*pow(L,-1,p)%p
    assert (R*R-d)%p==0 and (4*a-b)%p==0
    assert (f+R)*(N+J*R)*pow(g*(N-J*R),-1,p)%p==5
    print('97 R,s',R,5)
verify(173,110,8435653,2898,-193,1,173*110,2,5,1,22149,1,(7,20353))
verify(181,142,333245797,17634,4721,1,181*142,1,4,2,534,1,(13,26209))
verify(4,29407,8476779960709,58810,2910897,1,29407,5,10,1,22835749250,100212766488000001,(11,61,157,30103))
p,r,Y,s=97,83,47,5
c=2*pow((84+pow(4,-1,p)), -1,p)%p
assert (Y*Y-(1-s**3)**2-4*s**3*pow(c,-3,p))%p==0
src=Path('ordering_split.py').read_text()
exec(compile('x='+src.split('\nx=',1)[1],'ordering_split.py at 97','exec'))
assert F==(1,-12,84,-173,8148,-112908,912673) and l==53
