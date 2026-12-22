from itertools import product
from collections import Counter
def run(p):
 q=p*p
 ns=next(k for k in range(2,p) if pow(k,(p-1)//2,p)==p-1)
 A=[[ (i%p+j%p)%p +p*((i//p+j//p)%p) for j in range(q)] for i in range(q)]
 M=[[ (i%p*(j%p)+ns*(i//p)*(j//p))%p+p*((i%p*(j//p)+j%p*(i//p))%p) for j in range(q)] for i in range(q)]
 I=[0]+[next(j for j in range(1,q) if M[i][j]==1) for i in range(1,q)]
 neg=M[p-1]
 def trim(a):
  while a and not a[-1]:a.pop()
  return a
 def sc(x,a):return trim([M[x][t] for t in a])
 def mul(a,b):
  t=[0]*(len(a)+len(b)-1)
  for i,x in enumerate(a):
   for j,y in enumerate(b):t[i+j]=A[t[i+j]][M[x][y]]
  return trim(t)
 def add(a,b):
  if len(a)<len(b):return add(b,a)
  return trim([A[x][y] for x,y in zip(a,b)]+a[len(b):])
 def divide(a,b):
  a=list(a);n=len(a)-len(b)+1;t=[0]*max(0,n)
  for i in reversed(range(n)):
   t[i]=M[a[len(b)-1+i]][I[b[-1]]]
   for j,y in enumerate(b):a[i+j]=A[a[i+j]][M[neg[t[i]]][y]]
  return trim(t),trim(a)
 def gcd(a,b):
  while b:a,b=b,divide(a,b)[1]
  return a
 def conj(a):
  return [M[1 if j%2==0 else p-1][x%p+p*((p-x//p)%p)] for j,x in enumerate(a)]
 def cube(a):return mul(mul(a,a),a)
 def rad3(a,i):
  inf=(i+1-len(a))%3!=0
  # multiplicities from successively peeling squarefree radicals for p>i
  assert p>i
  d=0;r=0
  while len(a)>1:
   m=gcd(a,[M[j][a[j]] for j in range(1,len(a))])
   d+=1
   r+=(len(a)-len(m))*(1 if d%3==1 else -1 if d%3==0 else 0)
   a=m
  return r+inf
 L=[x%p for x in [1,3,0,-12,0,0,27,-27]]
 Q=[x%p for x in [1,0,9,0,9]]
 print(p,ns,'gcd',len(gcd(L,conj(L))),len(gcd(L,Q)),len(gcd(Q,[0,18%p,0,36%p])))
 assert len(gcd(L,conj(L)))==1 and len(gcd(L,Q))==1 and len(gcd(Q,[0,18%p,0,36%p]))==1
 LL=[[1]]+[[i,1] for i in range(q)]
 ts=[(i,j) for i in range(5,8) for j in range(i-3,i+1) if i+2*j<=15]
 assert ts==[(5,2),(5,3),(5,4),(5,5),(6,3),(6,4),(7,4)]
 for i,j in ts:
  B=[0]*(3-i+j)+Q
  stats=Counter();surv=[]
  for a,b in product(LL if j%3 else [[1]], LL if j>=3 else [[1]]):
   X=mul(mul(a,a) if j%3==2 else a,cube(b))
   U=mul(conj(L),X);V=conj(U)
   R=divide(U,B)[1];T=divide(V,B)[1]
   if not R or not T:raise AssertionError
   assert len(R)==len(T)
   c=M[neg[R[-1]]][I[T[-1]]]
   if add(R,sc(c,T)):continue
   stats['pair']+=1
   C,rest=divide(add(U,sc(c,V)),B)
   assert not rest and C and len(C)<=i+1
   h=rad3(C,i)
   stats[h]+=1
   if h<=(3 if j%3==0 else 1):
    surv.append((a,b,c,C,h))
  print(i,j,stats,len(surv),surv[:5])
  assert not surv
  if p==11:assert stats['pair']==[1,0,0,1,0,3,10][ts.index((i,j))]
if __name__=='__main__':
 for p in (11,17):run(p)
