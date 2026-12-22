"""Exact finite graphs using height reduction and parity. No dependencies."""
from height import pairs
from itertools import product

def mul(a,b,p):
 c=[0]*(len(a)+len(b)-1)
 for i,x in enumerate(a):
  if x:
   for j,y in enumerate(b):
    c[i+j]+=x*y
 return [x%p for x in c]

def cube(a,p):
 return mul(mul(a,a,p),a,p)

def add(a,b,p):
 n=max(len(a),len(b))
 return [(x+y)%p for x,y in zip(a+[0]*(n-len(a)),b+[0]*(n-len(b)))]

def gcddeg(a,b,p):
 a=list(a);b=list(b)
 while b:
  while b and b[-1]==0:b.pop()
  if not b:break
  t=pow(b[-1],-1,p)
  while len(a)>=len(b):
   c=t*a[-1]%p
   for j,x in enumerate(b):a[j+len(a)-len(b)]=(a[j+len(a)-len(b)]-c*x)%p
   while a and not a[-1]:a.pop()
  a,b=b,a
 return len(a)-1

def verify(u,p):
 b=len(u)-1
 v=[x*(-1)**(b-i)%p for i,x in enumerate(u)]
 if not sum(u)%p or not sum(v)%p or gcddeg(u,v,p):return
 d=mul([3,0,6],cube(mul(u,v,p),p),p)
 u9=cube(cube(u,p),p)
 right=mul([1,1,-1,-1],u9,p)
 right=[x*(1+(-1)**(b+i))%p for i,x in enumerate(right)]
 h=max((i for i,x in enumerate(right) if x),default=-1)
 a=(h-2-6*b)//3
 if a<0 or a>b or h!=3*a+2+6*b or (b-a)%2:return
 # A^9 - (3+6r^2) A^3 (UV)^3 = right.
 root=pow((-right[h]*pow(6,-1,p))%p,(2*p-1)//3,p)
 A=[0]*a+[root]
 k=pow(-18*root*root,-1,p)
 def lhs():
  t=cube(A,p)
  return add(cube(t,p),mul(t,[-x for x in d],p),p)
 for j in range(2,a+1,2):
  A[a-j]=(right[h-j]-lhs()[h-j])*k%p
 if add(lhs(),[-x for x in right],p).count(0)!=len(right):return
 if gcddeg(A,u,p) or gcddeg(A,v,p):return
 return (A,u,v)

def candidates(p,b):
 if b%2:
  for t in product(range(p),repeat=b-1):
   # U'(0) = -U(0)/9 from the coefficient of r.
   v=list(t)+[1]
   yield [(-9*v[0])%p]+v
 else:
  for t in product(range(p),repeat=b):
   yield list(t)+[1]

def run(p,b):
 seen=0;s=[]
 for u in candidates(p,b):
  seen+=1
  z=verify(u,p)
  if z:s.append(z)
 print('p=%d b=%d count=%d survivors=%s'%(p,b,seen,s),flush=True)
 return seen,s

if __name__=='__main__':
 for b in range(4):
  for p in sorted({p for p,e,k in pairs(b)}):
   n,s=run(p,b)
   if s:assert (p,b,s)==(5,0,[([3],[1],[1])])
