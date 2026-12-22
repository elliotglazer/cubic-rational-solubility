from math import isqrt

def fac(n):
 i=2
 while i*i<=n:
  if n%i==0:
   yield i
   while n%i==0:n//=i
  i+=1
 if n>1:yield n

def pairs(b):
 for e in range(2-b%2):
  D=324*b+84-27*e
  for k in range(isqrt(D)+1):
   if k%3 and k%2==e:
    for p in fac(D-k*k):
     if p%3==2 and p>=5:
      yield p,e,k
if __name__=='__main__':
 for b in range(8):
  print(b,sorted({p for p,e,k in pairs(b)}))
