"""Numerical consequences of the two residual height tests in inert.md."""
from collections import defaultdict
from functools import lru_cache
from math import isqrt
from height import fac

@lru_cache(None)
def possibilities(d,m):
 out=defaultdict(set)
 if d==1 and m<=8:return out
 for r in (8,14,20):
  if d==1 and r!=20:continue
  for j in range(2):
   if d==1 and j==1 and (m//2)%2!=0:continue
   for I in range(100):
    D=216+108*I-12*r-27*j
    if D>min(54*d*(2*d+3*m)-24*d,54*d*34):break
    if D<=0:continue
    if d==1 and I!=1+3*(m//2):continue
    for k in range(isqrt(D)+1):
     if k%2!=j or not k%3:continue
     N=D-k*k
     assert N>0 and N%4==0
     for p in fac(N):
      if p>5 and p%3==2:out[p].add((D,k,N))
 return out

def allowed(d,e,m,n,strong=True):
 a=possibilities(d,m);b=possibilities(e,n)
 for p in set(a)&set(b):
  for D,k,N in sorted(a[p]):
   for E,l,M in sorted(b[p]):
    if D*e+E*d>54*34*d*e:continue
    if strong and d+e==5:
     if N!=M:continue
     if (k-l)%9 and (k+l)%9:continue
    yield p
    break
   else:continue
   break

def run(strong=True):
 out=set()
 for d in range(1,3):
  for e in range(d,6-d):
   local=set()
   for m in range(2,14,2):
    for n in range(2,15-m,2):
     if d==1 and d+e==5:continue
     local.update(allowed(d,e,m,n,strong))
   print('d1 d2',d,e,'count',len(local),'max',max(local,default=0))
   out.update(local)
 print('all',len(out),sorted(out))
 return out
if __name__=='__main__':
 a=run(False)
 b=run(True)
 print('difference',a-b)
