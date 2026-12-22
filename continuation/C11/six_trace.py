from math import gcd
from fractions import Fraction
from functools import reduce
from operator import mul
class Pol:
 def __init__(self,t):
  if isinstance(t,Pol):t=t.w
  if isinstance(t,int):t=[t]
  self.w=list(t)
  while self.w and self.w[-1]==0:self.w.pop()
 def __add__(f,g):
  g=Pol(g)
  return Pol([f[i]+g[i] for i in range(max(len(f.w),len(g.w)))])
 __radd__=__add__
 def __neg__(f):return Pol([-t for t in f.w])
 def __sub__(f,g):return f+(-Pol(g))
 def __rsub__(f,g):return (-f)+g
 def __getitem__(f,i):return f.w[i] if 0<=i<len(f.w) else 0
 def __mul__(f,g):
  g=Pol(g)
  return Pol([sum(a*g[i-j] for j,a in enumerate(f.w)) for i in range(len(f.w)+len(g.w))])
 __rmul__=__mul__
 def __pow__(f,n):return reduce(mul,[f]*n,Pol(1))
 def __repr__(f):return str(f.w)
 def div(f,g):
  a=f;g=Pol(g);b=Pol(0)
  while len(a.w)>=len(g.w):
   x=Pol([0]*(len(a.w)-len(g.w))+[Fraction(a.w[-1],g.w[-1])])
   b+=x;a-=x*g
  return b,a
 def factors(f):
  a=f;r={}
  for x in [s,s+1,s-1,3*s**2+1,s**2+s+1,s**2-s+1,3*s**2+3*s+1,3*s**2-3*s+1]:
   while a.w:
    b,t=a.div(x)
    if t.w:break
    a=b;r[str(x)]=r.get(str(x),0)+1
  return r,a
s=Pol([0,1]);q=s**2;D=1-q
W=2*(3*q+1)
b=3*s*(q+2);a=s**3-b
f1=-2*a*b+12*D**3
f2=b**2+12*D**3
w1=f1 # divided by 2W
w2=4*W**2*f2-f1**2 # divided by 8 W^3
c=8*W**4-4*W**2*f1+w2
if __name__=='__main__':
 for f in [w1,w2,c,c+s**3*8*W**3,c-s**3*8*W**3]:
  print(f,f.factors())
