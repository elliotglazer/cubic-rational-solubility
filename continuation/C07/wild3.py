from itertools import product
from collections import defaultdict,Counter
import sys
sys.path.insert(0,'../C08')
from cubic3 import F
class Ext:
 def __init__(self,b,n=14):
  self.n=n;self.b=b;self.f=F((1,b,0));self.x=self.f.X()
  self.one=self.red([1]);self.z=self.red([0,1]);self.pi=self.red([c for i in range(n//2) for c in (-(-b)**(i-1) if i else 0,0)])
  self.j=self.mul(self.z,self.pi)
  self.pip=[self.power(self.pi,i) for i in range(9)]
  self.cubes={self.power(self.red([s]+list(v)),3)[:10] for s in [-1,1] for v in product([0,1,-1],repeat=4)}
  self.zeta=self.scale(self.add(self.scale(self.one,-1),self.j),pow(2,-1,3**8))
  self.beta=self.scale(self.add(self.scale(self.one,-26),self.scale(self.j,6)),pow(28,-1,3**8))
  self.lab={}
  for i,r in product(range(3),repeat=2):
   d=self.mul(self.power(self.zeta,i),self.power(self.beta,r))
   for u in self.cubes:
    t=self.mul(d,u)[:10]
    assert t not in self.lab or self.lab[t]==(i,r)
    self.lab[t]=i,r
  self.classmap={}
  for v in self.f.u:
   x=self.f0(v);self.classmap[x[:10]]=self.f.un[v]
  self.rep={self.f.un[v]:v for v in self.f.u if v[0]==1}
  self.zero=self.f.un[self.f.one]
  self.den=self.add(self.one,self.scale(self.pi,b))
  self.base=self.scale(self.power(self.den,-1),-pow(2,-1,3**8))
 def red(self,x):
  n=self.n
  y=list(x[:n])+[0]*(n-len(x))
  for i in range(n):
   z=(y[i]+1)%3-1;q=(y[i]-z)//3;y[i]=z
   if not q:continue
   for k,p in enumerate(range(i+6,n,2)):y[p]-=q*(k+1)*(-self.b)**k
  return tuple(y)
 def mul(self,x,y):
  n=self.n;z=[0]*n
  for i,u in enumerate(x):
   if u:
    for j,v in enumerate(y[:n-i]):z[i+j]+=u*v
  return self.red(z)
 def scale(self,x,t):return self.red([u*t for u in x])
 def add(self,x,y):return self.red([u+v for u,v in zip(x,y)])
 def power(self,x,k):
  if k<0:k%=2*3**9
  if k==0:return self.one
  if k==1:return x
  z=self.power(self.mul(x,x),k//2)
  return self.mul(z,x) if k%2 else z
 def f0(self,v):
  return self.red([sum(u*self.pip[i][j] for i,u in enumerate(v)) for j in range(self.n)])
 def cl(self,t):return self.classmap[t[:10]]
 def xt(self,t):return len(self.x[0,self.cl(t)])
 def h_opts(self,h):
  jh=self.mul(h,self.j)
  out=defaultdict(list)
  for v in product(range(-1,2),repeat=7):
   a=self.f0(v)
   x=self.add(a,jh)
   s=next(i for i,z in enumerate(x) if z)
   if s%3:continue
   k=self.lab.get(x[s:s+10])
   if k:out[k].append(v)
  return out
 def summary(self):
  print('b=',self.b,'x0',len(self.x[0,self.zero]),len(self.cubes),self.pi,self.j,self.base)
  for mu,vs in sorted(self.rep.items()):
   h=self.mul(self.base,self.f0(vs)); o=self.h_opts(h)
   if not (1,0) in o:continue
   print('mu',vs,len(self.x[0,mu]),'h',h[::2], 'nr', {k:len(z) for k,z in o.items() if k[0]==1})
   units={v[:5] for v in o[1,0] if v[0]}
   small={v for v in o[1,0] if not v[0]}
   print(' u',units,'s',small)
if __name__=='__main__':
 for b in [-1,1]:Ext(b).summary()
def verify():
 for b in [-1,1]:
  e=Ext(b,n=16)
  mu=e.red([1 if b<0 else 16])
  h=e.mul(e.base,mu)
  assert len(e.cubes)==18 and e.xt(mu)==e.xt(e.one)==3
  assert (e.cl(mu)==e.zero)==(b<0)
  opts=e.h_opts(h)
  print("b",b,"mu class",e.rep[e.cl(mu)])
  C=e.add(e.one,e.scale(e.mul(e.power(h,2),e.power(e.den,-1)),-1))
  cod=e.mul(e.scale(C[6:],-1),e.power(e.red([1,0,b]),3))
  print("  normalized constant grades",cod[:8:2])
  assert cod[0]==(0 if b<0 else 1)
  assert cod[2]==(0 if b<0 else -1) # θ²≡−π
  for key in product([1,2],range(3)):
   vals=opts[key]
   assert len(vals)==2
   assert sorted(next(i for i,t in enumerate(v) if t) for v in vals)==[3,4]
   M=e.add(e.f0(vals[0]),e.scale(e.f0(vals[1]),-1))
   assert M[:6]==(0,)*6 and M[6]
   # Divide by −π³. In F^*/F^*³ this has no effect.
   M=e.mul(M[6:],e.power(e.red([1,0,b]),3))
   for ell in [-1,0,1]:
    m=e.add(M,e.red([0]*8+[ell]))
    assert e.xt(e.mul(m,e.den))==(9 if b<0 else 3)
    for l in [1,4,16]:
     assert e.xt(e.mul(e.mul(m,e.power(e.den,-1)),e.red([l])))==(3 if b<0 else 9)
   print(' ',key,'a,a\' digits',vals[0][3:],vals[1][3:],"X0,T",(2,1) if b<0 else (1,2))
if __name__=='__main__' and 'verify' in sys.argv:verify()
