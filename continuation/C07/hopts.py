from q3split import *
from itertools import product
from functools import lru_cache
one=(1,0)
def rem(a):return tuple(x%729 for x in a)
def sqrt(a):
 assert a[0]%3==1
 r=(1,0)
 for _ in range(7):
  d=diff(a,mul(r,r)); r=rem(plus(r,mul((365,0),mul(d,r))))
 return r
@lru_cache(None)
def hh(c,w):
 res={}
 for x,y in product(range(81),range(9)):
  z=(x,y)
  if not nm(z) or z[0]%3!=1: continue
  if C(z)==c and C(plus(z,one))==sub(w,c):res[x%9,y%9]=z
 return list(res.values())
if __name__=='__main__':
 for w in [zero+t for t in vec]:
  for c in [(0,0,0,1),(0,0,0,2)]:
   o={}
   for a,b in product(hh(c,w),hh(c,neg(w))):
    m=sqrt(mul(plus(a,one),plus(b,one)))
    if not nm(diff(m,one)):continue
    x=C(plus(m,one));y=C(diff(m,one));
    o[Wpair(w,x),Wpair(w,y)]=a,b,m,x,y
   print(w,c,len(hh(c,w)),len(hh(c,neg(w))),o)
