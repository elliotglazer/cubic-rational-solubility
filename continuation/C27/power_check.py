"""Exact split-algebra checks, using two entries rather than the j basis."""
from fractions import Fraction as Q
from itertools import product
def C(a,b):return Q(a),Q(b)
def bar(x):return x[::-1]
def N(x):return x[0]*x[1]
def mul(*args):
 x,y=Q(1),Q(1)
 for a,b in args:x*=a;y*=b
 return x,y
def scl(x,r):return x[0]*r,x[1]*r
def inv(x):return scl(bar(x),1/N(x))
def power(x,n):return tuple(t**n for t in x)
def sub(x):return x[0]-x[1] # (2j) Im
def test(F,B,t,z):
 R=N(F);phi=scl(F,R)
 A=mul(B,power(t,3),phi)
 Ap=mul(B,power(z,6),power(phi,2))
 H,P,G=sub(A),-sub(Ap),sub(mul(A,bar(Ap)))
 assert H==R*sub(mul(B,power(t,3),F))
 assert P==-R**2*sub(mul(B,power(z,6),power(F,2)))
 assert G==R**4*sub(mul(power(mul(t,power(bar(z),2)),3),bar(F)))
 if not H*P*G:return False
 h=scl(mul(bar(Ap),inv(bar(A))),H/P)
 assert tuple(x+1 for x in h)==scl(inv(bar(A)),G/P)
 return H,P,G,h
def val(x,p):
 assert x
 z=0
 while x.numerator%p==0:x/=p;z+=1
 while x.denominator%p==0:x*=p;z-=1
 return z,x
def cube(x,p):
 d,u=val(x,p)
 a=u.numerator*pow(u.denominator,-1,p)%p
 return d%3==0 and pow(a,(p-1)//3,p)==1
count=0;ram=0
for i,j,k,l in product(range(1,6),repeat=4):
 F=C(i,j)
 B=C(Q(k,l),Q(l,k))
 t=C(i+l,k+j);z=C(i+j,k+l)
 if test(F,B,t,z):count+=1
 for p in (7,13,19,31):
  F=C(i*p,j)
  if (i+l)*(k+j)*(i+j)*(k+l)%p==0:continue
  H,P,G,h=test(F,B,t,z)
  assert cube(H/P*F[0]/F[1],p)
  assert cube(H*P*G/B[0]*F[1]/F[0],p)
  assert val(1+h[0],p)[0]==val(h[1],p)[0]==1
  ram+=1
print(count,'open split identities;',ram,'exceptional support and flex checks')
