"""Exact polynomial identity of sextic.md §9, integral coefficients in four variables."""
from itertools import combinations
from collections import defaultdict
class P(dict):
 def __add__(a,b):
  if type(b)==int: b=P({(0,0,0,0):b})
  r=P(a)
  for k,c in b.items(): r[k]=r.get(k,0)+c
  return P((k,c) for k,c in r.items() if c)
 __radd__=__add__
 def __mul__(a,b):
  if type(b)==int:return P((k,b*c) for k,c in a.items() if b*c)
  r=defaultdict(int)
  for k,c in a.items():
   for j,d in b.items():r[tuple(x+y for x,y in zip(k,j))]+=c*d
  return P((k,c) for k,c in r.items() if c)
 __rmul__=__mul__
 def __neg__(a):return a*(-1)
 def __sub__(a,b):return a+(-b)
 def __rsub__(a,b):return -a+b
 def __pow__(a,b):
  y=P({(0,0,0,0):1})
  for _ in range(b): y=y*a
  return y
v=[P({tuple(int(i==j) for i in range(4)):1}) for j in range(4)]
r=[1]
for x in v:r=[(r[k-1] if k else 0)-(x*r[k] if k<len(r) else 0) for k in range(len(r)+1)]
a,b,c,d,_=r
# G=u²+eu+f, and H reduces to hu+j on G=0.
e=2*b-c*d; f=b*b-c*a
h=e*e-f-3*b*e+3*b*b-c**3
j=e*f-3*b*f+b**3
R=f*h*h-e*h*j+j*j
Q=1
for x,y in combinations(v,2):Q*=x*x+x*y+y*y
assert R and not R+c**3*Q
print('Res(G,H) terms',len(R),'degree',set(sum(k) for k in R),'remainder terms',len(R+c**3*Q))
