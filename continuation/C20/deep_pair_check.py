"""Exact congruences, grade conditions and finite certificate for deep-pair.md."""
from math import isqrt
from pathlib import Path
from itertools import product

# Squares in F9 in the basis (1,i).
squares={((a*a-b*b)%3,2*a*b%3) for a,b in product(range(3),repeat=2)}
assert squares=={(0,0),(1,0),(2,0),(0,1),(0,2)}
for j in (1,2):
    assert (1,j) not in squares and (2,j) not in squares and (0,j) in squares
print('F9 critical residues checked')

def prime(p):
    return p>=2 and all(p%q for q in range(2,isqrt(p)+1))
t=99;d=4+3*t*t;W=4;V=4+6*t*t;U=3*t**3
D=V*V+U*U
J=360046478;N=4639479930000001
assert (d,V,U,D)==(29407,58810,2910897,8476779960709)
assert W**3+3*W*D==4*d**3 and D%8==5 and J*J*D<N*N
assert D-16==3**5*11**2*61*157*30103
assert all(prime(p) for p in (11,61,157,30103))
assert (V+4)*(N+4*J)*(N-4*J)%11!=0 and U%11==0
for p in (61,157,30103):
    val=(V+4)*(N+4*J)*pow(U*(N-4*J),-1,p)%p
    assert (1+val**3)%p
    print('p,s,1+s^3',p,val,(1+val**3)%p)

# R = V mod 3^14 since U has valuation seven and R = V mod 3.
assert U%3**7==0 and U%3**8!=0 and V%3==1
assert (2*V*(N+J*V)+487*U*(N-J*V))%3**14==0 and (N-J*V)%3
# v3(R-W)=5 by D-W^2.
print('s=-487 mod 3^7, v3(b)=5, v3(x),v3(1-y)=6,9')
p,r,Y=97,83,47
assert (r*r-D)%p==0
s=(V+r)*(N+J*r)*pow(U*(N-J*r),-1,p)%p
c=2*d*pow(r+4,-1,p)%p
assert s==5 and (Y*Y-(1-s**3)**2-4*s**3*pow(c,-3,p))%p==0
src=Path('ordering_split.py').read_text()
exec(compile('x='+src.split('\nx=',1)[1],'ordering_split.py at 97','exec'))
assert F==(1,-12,84,-173,8148,-112908,912673) and l==53
