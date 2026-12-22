"""Arithmetic and H=Q3(i,zeta) local consistency checks for ramified-order.md."""
from itertools import product
from math import isqrt
from pathlib import Path
def prime(n):
    return n>1 and all(n%q for q in range(2,isqrt(n)+1))
def verify(a,b,D,U,f,h,J,k,ell,t,lead,extra):
    assert a**3*U**2+3*a*b*b*D==4*b**3*U**2
    assert D%8==5 and f*f+h*h==D and (4*a-b)%97==0
    assert h<0 or a>b
    assert (b-a)%3**k==0 and (b-a)//3**k*b%3==lead
    m=3**(ell+(1 if ell==3 else 0))
    R=next(r for r in range(U%3,m,3) if (r*r-D)%m==0)
    assert (f+R)*(1+J*R)*pow(h*(1-J*R),-1,m)%m==t
    A=1+t**3
    assert A%3**ell==0 and (A//3**ell)%3
    if k==2:assert (A//27)**2%9==7 and lead==1 and ell==3
    else:assert 2*ell-3*k==1 and lead==2
    print('a,k,ell,s,m',a,k,ell,t,m)
    z=abs(a**3-b**3)
    for q in (2,3,*extra):
        assert prime(q)
        while z%q==0:z//=q
    assert z==1
    for q in extra:
        r=U*a*pow(b,-1,q)%q
        assert (r*r-D)%q==0
        X=(f+r)*(1+J*r)%q;Y=h*(1-J*r)%q
        assert (X**3+Y**3)%q
        print('tame p,s',q,X*pow(Y,-1,q)%q if Y else 'pole')
    R=84*U%97
    assert (R*R-D)%97==0
    assert (f+R)*(1+J*R)*pow(h*(1-J*R),-1,97)%97==5
    print('97 R,s',R,5)
verify(181,142,333245797,25702,17634,4721,1698,1,2,2,2,(13,26209))
verify(173,110,8435653,19030,2898,-193,4689,2,3,35,1,(7,20353))
verify(20,371,85104685,1855,1854,-9037,8469,3,5,80,2,(13,48487))
p,r,Y,s=97,83,47,5
c=2*pow(84+pow(4,-1,p),-1,p)%p
assert (Y*Y-(1-s**3)**2-4*s**3*pow(c,-3,p))%p==0
src=Path('ordering_split.py').read_text()
exec(compile('x='+src.split('\nx=',1)[1],'ordering_split.py at 97','exec'))
assert F==(1,-12,84,-173,8148,-112908,912673) and l==53

src=Path('../../checks/scalar-plane.py').read_text()
exec(compile(src.split('def S4')[0],'scalar-plane.py','exec'))
S=make(2)
A,=[a for a in S if a[2]==1 and act(a,1)==neg(a) and act(a,-1)==a]
V={a for a in S if act(a,1)==neg(a)}
N=(0,0,0,0,0,1)
zeta=ka((-1,1,0,0))
# (-1+lambda)/2=zeta, hence divide by 2 as a cube class
zeta=add(zeta,ka((2,0,0,0)),-1)
W=span([zeta,N])
assert span(S[A])==span(S[neg(A)])==V
assert span(S[Z])&V==W
assert {a for a in V if act(a,-1)==a}==span([A])
assert {a for a in V if act(a,-1)==neg(a)}==W
for C,sign in [(A,1),(neg(A),-1)]:
    choices=[u for u in cl if u[0]%3==0 and u[2]%3==sign%3 and ka(u)==zeta and add(add(C,zeta),ka(km(u,Q)))==Z]
    assert choices
    print('C, residue choice lifting zeta',C,choices[0])
print('first scalar sign spaces checked, A, zeta, N',A,zeta,N)
