"""Exact verification of the Q(u) model using generic quadratic arithmetic."""
from fractions import Fraction as Q
from compact import coeff
from itertools import product
class A:
 # D^2=12u^3-3
 def __init__(self,a,b=0):self.a=Q(a);self.b=Q(b)
 def __add__(x,y):
  return A(x.a+y.a,x.b+y.b) if isinstance(y,A) else A(x.a+y,x.b)
 __radd__=__add__
 def __neg__(x):return A(-x.a,-x.b)
 def __sub__(x,y):return x+(-y)
 def __rsub__(x,y):return y+(-x)
 def __mul__(x,y):
  if isinstance(y,A):
   return A(x.a*y.a+S*x.b*y.b,x.a*y.b+x.b*y.a)
  return A(x.a*y,x.b*y)
 __rmul__=__mul__
 def __pow__(x,n):
  if n==0:return A(1)
  if n<0:return x.inv()**(-n)
  if n==1:return x
  r=x**(n//2);return r*r*(x if n%2 else 1)
 def inv(x):
  n=x.a*x.a-S*x.b*x.b
  return A(x.a/n,-x.b/n)
 def __truediv__(x,y):
  return x*y.inv() if isinstance(y,A) else x*(Q(1)/y)
 def __rtruediv__(x,y):return x.inv()*y
 def __repr__(x):return f'({x.a})+({x.b})D'

def lp(a):return {tuple(int(i==j) for i in range(4)):v for j,v in enumerate(a) if v is not None}
def mul(*args):
 h={(0,0,0,0):A(1)}
 for f in args:
  g={}
  for a,c in h.items():
   for b,d in f.items():
    e=tuple(i+j for i,j in zip(a,b))
    g[e]=g.get(e,0)+c*d
  h=g
 return h

def test(U):
 global S
 S=12*U**3-3;D=A(0,1);u=Q(U)
 v=u**3; Z=1-3*v
 t=(3+D)/(3-D);z=(1-D)/2;n=D/(3*u);K=2-z
 B=1+n+n*n
 J=t**3*z/(1-z)
 m=-3*n/B; r=27*v*z/K**3; c=(m+1)/J
 s=m-3;j=2*m+3;k=m+3
 q=(1-n)/(B*t*t*z)
 a=lp([u*q*(1-z),u*q*(1-z)*D,None,None])
 x=lp([u/((1+n)*t),-D*u/((1+n)*t),None,None])
 y=lp([None,None,1/(3*(1-n*n)),None])
 o=lp([None,None,9*u*(1+2*v+3*v*n**3)/(2*K**3*(1-n**3)),27*u*v*(1-v)/K**3])
 scale=(1-n)*z/(q**3*u*u*Z)
 H={}
 def take(co,*args):
  for e,b in mul(*args).items():H[e]=H.get(e,0)+co*b
 take(1,a,a,a)
 take(-3*c*s,a,x,y)
 take(3*c*m*s,a,y,y)
 take(3*c/r,a,o,o)
 take(c*s*s/9,x,x,x)
 take(-c*s*j/(3*r),x,o,o)
 take(-2*c*m*m*s*(r-1)/(3*r),x,y,o)
 take(c*m*s*s*j/3,x,y,y)
 take(-c*m*k*(r-1)/(9*r*r),o,o,o)
 take(c*s*k*j/(3*r),o,o,y)
 take(c*m*m*s*k*(r-1)/(3*r),o,y,y)
 take(c*s*s*(-m*j*k-27*c)/9,y,y,y)
 C=coeff(u)
 for e in product(range(4),repeat=4):
  if sum(e)!=3:continue
  R=H.get(e,0)*scale-C.get(''.join(map(str,e)),0)
  assert not R.a and not R.b,(e,U,R)

if __name__=='__main__':
 for u in range(2,162): test(u)
 print('Passed 160 exact quadratic specializations of all 20 coefficients.')
