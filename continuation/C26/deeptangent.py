"""Explore 3-adic tangent products at the denominator cusp, by exact rational arithmetic."""
from fractions import Fraction as Q
import sys
sys.path.insert(0,'../C10')
from local import scaled,vp,reduce
from math import prod
def model(e):
 F=scaled(e)
 return {tuple(map(int,k)):q*3**int(k[2])/Q(3)**(1+2*int(k[3])) for k,q in F.items()}
def deriv(F,i):
 return {tuple(e-int(i==j) for j,e in enumerate(k)):q*k[i] for k,q in F.items() if k[i]}
def val(F,z): return sum(q*prod(x**e for x,e in zip(z,k)) for k,q in F.items())
def cl(x):
 e=vp(x)
 if e>=80:return None
 u=reduce(x/Q(3)**e,9)
 return (e%3,{1:0,8:0,2:1,7:1,4:2,5:2}[u])
def add(a,b):return tuple((t+z)%3 for t,z in zip(a,b))
def neg(a):return tuple(-t%3 for t in a)
def sqrt3(x,d):
 k=vp(x)
 if k%2 or k>75:return None
 u=x/Q(3)**k
 if reduce(u)!=1:return None
 t=1
 for n in [2,4,8,16,32,64]:
  if n//2>=d:break
  t=reduce(Q(t)+Q(u-t*t,2*t),3**n)
 return t*Q(3)**(k//2)
def tangent(F,D,R,H,z,d=18):
 for j in [2,4,8,16,32,64]:
  if j//2>=d:break
  z[0]=reduce(z[0]-val(F,z)/val(D[0],z),3**j)
 assert vp(val(F,z))>=d
 # tangent vector a*r+b*w
 fx=val(D[0],z)
 a=[-val(D[2],z),0,fx,0]
 b=[-val(D[3],z),0,0,fx]
 def quad(a,b):return sum(val(H[i][j],z)*a[i]*b[j] for i in range(4) for j in range(4))
 A=quad(a,a);B=quad(a,b);C=quad(b,b)
 if vp(A)>vp(C): A,C=C,A;a,b=b,a
 v=B*B-A*C
 if vp(v)>40:return None
 if not A:return None
 w=sqrt3(v/(-3 if vp(v)%2 else 1),d)
 if not w:w=1
 # direction (w sqrt(k)-B)*a+A*b
 x=[A*yi-B*xi for xi,yi in zip(a,b)]
 y=[w*xi for xi in a]
 if sqrt3(v,d):
  return (0,cl(val(F,[s+t for s,t in zip(x,y)])),cl(val(F,[s-t for s,t in zip(x,y)])))
 d0=v/w**2
 r=val(F,x)+d0*sum(val(dy,y)*xi for xi,dy in zip(x,D))
 t=d0*val(F,y)+sum(val(dx,x)*yi for yi,dx in zip(y,D))
 return (1,cl(r*r-d0*t*t),vp(v)%2,reduce(v/Q(3)**vp(v)))
def permute(F,idx):return {tuple(m[i] for i in idx):q for m,q in F.items()}
def disks(F,depth=0,maxdepth=2):
 from itertools import product
 D=[deriv(F,i) for i in range(4)]
 residual=[]
 for h in range(4):
  for s in product(range(3),repeat=3-h):
   z=[0]*h+[1]+list(s)
   a=val(F,z)
   if reduce(a):continue
   if any(reduce(val(g,z)) for g in D):
    i=next(i for i,g in enumerate(D) if i!=h and reduce(val(g,z)))
    idx=[i,h]+[j for j in range(4) if j not in (i,h)]
    G=permute(F,idx)
    J=[deriv(G,i) for i in range(4)]
    H=[[deriv(d,j) for j in range(4)] for d in J]
    t=tangent(G,J,0,H,[z[j] for j in idx])
    if t:yield (t,z,depth)
   elif depth<maxdepth and vp(a)>=2:residual.append((z,h))
 if depth<maxdepth and residual:
  from forms import tr
  for z,h in residual[:4]:
   T=[[z[i] if j==h else 3*int(i==j) for j in range(4)] for i in range(4)]
   H=tr(F,T,False)
   e=min(vp(q) for q in H.values())
   H={m:c/Q(3)**e for m,c in H.items() if c}
   for t,v,d in disks(H,depth+1,maxdepth):
    def fix(a):
     if a is not None:return add(a,(e%3,0))
    if t[0]==0:t=(0,fix(t[1]),fix(t[2]))
    else:t=(1,fix(fix(t[1])),*t[2:])
    yield t,[sum(q*y for q,y in zip(row,v)) for row in T],d
def collect(e,N=6):
 F=model(e)
 D=[deriv(F,i) for i in range(4)]
 H=[[deriv(d,j) for j in range(4)] for d in D]
 pts={}
 for r in range(N):
  for w in range(N):
   for x in [1,2]:
    z=[x,1,r,w]
    if reduce(val(F,z)) or not reduce(val(D[0],z)):continue
    t=tangent(F,D,0,H,z)
    if t and t not in pts:pts[t]=(x,r,w)
 return pts
if __name__=='__main__':
 for e in [-9,-36,-63,-81,-324,-729,-6561,-59049]:
  pts=collect(e)
  S={c for t in pts if t[0]==0 for c in t[1:]}
  P={neg(t[1]) for t in pts if t[0]}|{neg(add(c,d)) for c in S for d in S}
  print(e,'rational',sorted(S),'centers',sorted(P),pts)
