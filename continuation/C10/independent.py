from fractions import Fraction as F

def sparse(m,r,a,x,y,o):
 c=m+1-m**3*(r+1)**2/(27*r)
 s=m-3
 j=2*m+3
 k=m+3
 S=s*x*y-m*s*y*y-o*o/r
 V=s**2*x**3-3*s*j*x*o**2/r-6*m**2*s*(r-1)*x*y*o/r+3*m*s**2*j*x*y*y-m*k*(r-1)*o**3/r**2+3*s*k*j*o**2*y/r+3*m**2*s*k*(r-1)*o*y*y/r+s*s*(m**3*(r+1/r)-9*m*m-36*m-27)*y**3
 return c,S,V/9

class A:
 def __init__(self,v):
  self.v=v if type(v) is list else [v,0,0]
 def __add__(x,y):
  if not isinstance(y,A): y=A(y)
  return A([a+b for a,b in zip(x.v,y.v)])
 __radd__=__add__
 def __neg__(x): return A([-a for a in x.v])
 def __sub__(x,y): return x+(-y)
 def __rsub__(x,y):return y+(-x)
 def __mul__(x,y):
  if not isinstance(y,A): y=A(y)
  a,b,c=x.v;d,e,f=y.v
  return A([a*d+r*(b*f+c*e),b*d+a*e+r*c*f,c*d+b*e+a*f])
 __rmul__=__mul__
 def __pow__(x,n):
  if not n:return A(F(1))
  return x*x**(n-1)
 def __truediv__(x,n): return x*F(1,n)
 def tr(x): return x.v[0]*3
 def adj(x): return x*x-x.tr()*x+(x.tr()**2-(x*x).tr())/F(2)
 def norm(x): return (x*x.adj()).v[0]

def test(m,r_,a,x,y,o):
 global r
 m,r=F(m),F(r_)
 c,S,V=sparse(m,r,a,x,y,o)
 q=A([0,F(1),0]); qi=q*q/r
 e=1+m*(1-q-qi)/3
 M=m*m-3-(m-1)*e
 p=(x+(m+3)*y-o)/(m*(r+1)); ll=(r*(x+(m+3)*y)+o)/(m*(r+1))
 T=y+p*q+ll*qi
 wantS=(e*T*T-M*T.adj()).tr()
 wantV=3*(e*M*T).tr()*(e*T*T).tr() - ((e*M.adj()+4*e*e*M)*T**3).tr()-12*c*T.norm()
 assert (c,S,V)==(e.norm(),wantS,wantV), (m,r,c-e.norm(),S-wantS,V-wantV)

if __name__=='__main__':
 for m,r_ in [(5,2),(-3,4),(1,1),(F(7,3),F(1,13)),(F(-3,7),F(12,17))]:
  for x in range(4):
   for y in range(4-x):
    for o in range(4-x-y):test(m,r_,0,x,y,o)
 print('Sparse identities passed')
 for m in range(1,10):
  for r_ in range(1,15):
   for x in range(4):
    for y in range(4-x):
     for o in range(4-x-y):
      test(m,r_,0,x,y,o)
 print('Passed exact coefficient comparison on 9 x 14 x 20 simplex grid')
