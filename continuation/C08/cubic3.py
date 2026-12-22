from itertools import product
from collections import defaultdict,Counter
class F:
 def __init__(self,eq):
  # π³ = 3(a+bπ+cπ²)
  self.rel=tuple(3*v for v in eq)
  X = list(product([0,1,-1],repeat=5))
  self.one=self.mod([1]); self.zero=self.mod([])
  self.u=[self.mod(z) for z in X if z[0]]
  self.cubes={self.mul(self.mul(z,z),z) for z in self.u}
  self.un={}
  for z in sorted(self.u):
   if z not in self.un:
    k=len(self.un)//len(self.cubes)
    for w in self.cubes:self.un[self.mul(z,w)] = k
  assert len(set(self.un.values()))==27
 def mod(self,vs):
  # reduce mod π^5 lattice by carrying ternary digits 3 = π³·(a+bπ+cπ²)^(-1) mod π^5
  a,b,c=[z//3 for z in self.rel]
  assert a%3
  v=(list(vs)+[0]*5)[:5]
  for j in range(5):
   r=(v[j]+1)%3-1
   q=(v[j]-r)//3
   v[j]=r
   if j+3<5:
    v[j+3]+=a*q
    if j+4<5:v[j+4]-=b*q
  return tuple(v)
 def mul(self,v,w):return self.mod([sum(v[i]*w[n-i] for i in range(n+1)) for n in range(5)])
 def add(self,v,w):return self.mod([a+b for a,b in zip(v,w)])
 def cls(self,e,x):return (e%3,self.un[x])
 def X(self):
  S=defaultdict(set)
  def small(h,l):
   x,a=h;y,b=l
   t=self.cls(x+y,self.mul(a,b))
   S[t].add(self.cls(x,a))
   S[t].add(self.cls(y,b))
   # every 1+h class and h class, inverse by changing H order
   S[t].add(self.cls(-x,self.mul(a,a)))
   S[t].add(self.cls(-y,self.mul(b,b)))
  for x in self.u:
   for j in range(8):
    y=self.add(self.one,self.mod([0]*j+list(x)))
    if y[0]:small((j,x),(0,y))
  return S
 def pair(self):
  s=self.X()
  y=lambda t:next(z for z in self.u if self.un[z]==t[1])
  Q={}
  for b in s:
   t=y(b)
   Q[b]=self.cls(-b[0],self.mul(t,t))
  return [(b,len(s[b]),s[b]==s[Q[b]]) for b in s]
if __name__=='__main__':
 for a,b,c in product([1],[0,1,-1],[0,1,-1]):
  z=F((a,b,c))
  print((a,b,c),len(z.X()[(0,z.un[z.one])]),Counter((k,v) for t,k,v in z.pair()))
