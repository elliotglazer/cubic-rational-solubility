from fractions import Fraction as F
from math import isqrt
from height import fac,pairs
from functools import lru_cache

@lru_cache(None)
def primes(d,m):
 if d==1:
  if m<=8:return set()
  return {p for p,e,k in pairs(m//2) if p>5}
 hmax=d*(2*d+3*m-F(4,9))
 out=set()
 for r in [8,14,20]:
  for j in [0,1]:
   I=0
   while True:
    D=216+108*I-12*r-27*j
    if D>54*hmax:break
    if D>0:
     for k in range(isqrt(D)+1):
      if k%2==j and k%3:
       N=D-k*k
       assert N>0 and N%4==0
       out|={p for p in fac(N) if p>5 and p%3==2}
    I+=1
 return out

if __name__=='__main__':
 allp=set()
 for d in range(1,3):
  for e in range(d,6-d):
   out=set()
   for m in range(2,14,2):
    for n in range(2,15-m,2):
     if d==1 and d+e==5:continue
     out|=primes(d,m)&primes(e,n)
   allp|=out
   print('degrees',d,e,'count',len(out),'max',max(out,default=0))
 print('all',sorted(allp))
 for m in (2,4,6,8,10):
  print(m,sorted(primes(2,m)))
