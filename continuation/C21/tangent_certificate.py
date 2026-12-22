"""Exact coefficient checks for the tangent construction over Q(s)."""
from rational import s, Rat
from contact_test import derivs, make, residual
from math import comb
F=s*s+2*s+4;G=4*s*s+2*s+1;J=2*s*s+3*s+2;E=s*s-s+1
a,b,d,g,K,L,X,Y,B=make(s)
assert X==-4*s*(s-2)*F**2*G**2/(81*(s+1)*J**4*E**2)
assert Y==4*s*F*G**2/(9*J**3*E)
assert B==(2*s-1)*s/(2-s)
# j^3 times the affine cubic is of degree at most 6. Its first
# three coefficients vanish, and the same holds at infinity by descent.
assert all(not u for u in derivs(s))
assert residual(s,1)==-8*s**2*F**5*G**5/(6561*(s+1)**4*J**6*E**4)
print('Both endpoints give triple contact. Constant term checked.')
J0=-a*d/(K*L)
dx=a*B*X**2+J0*Y
dy=-Y**2/(B*L**2)+J0*X
assert dy
m=-dx/dy
mb=-9*J*E/(2*s*(1-s)*G)
assert m==-9*J*E/(2*(s-1)*F)
assert L-m*mb==-81*J**2*E**2/(4*(s-1)**2*(2*s-1)*(s-2)*F*G)
print('Tangent slope and direction determinant checked.')
t2=3*(a*B*X-Y*m**2/(B*L**2)+J0*m)
t3=a*B-m**3/(B*L**2)
assert t2==4*s**4*(2*s-1)*(s-2)*F*G**4/(243*(s-1)**2*J**5*E**3)
assert t3==s**3*(2*s-1)*G**2*(4-s-2*s**2)/(18*(s-1)**3*F*J*E)
print('Quadratic and cubic tangent coefficients checked.')
from itertools import product
triples=list(product(range(3),repeat=3))
d=3**11
N=sum((3-len(set(a)))**3*(3-len(set(b)))**3
      for a in triples if a[0]==0 for b in triples
      if all(x!=y for x,y in zip(a,b)))
assert N==254
m=4*d-N
assert 2*m==1416668 and m%3==1
print('Proper colorings',N,'d, m, n',d,m,2*m)
