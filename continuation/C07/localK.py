from local import *
from functools import lru_cache
allvec=list(product(F,repeat=4))
@lru_cache(None)
def C(x):
 return neg(cls(nm(x)))+gam(x)
def plus(x,y):return x[0]+y[0],x[1]+y[1]
def diff(x,y):return x[0]-y[0],x[1]-y[1]
def lin(i,y):return tuple(i*a%3 for a in y)
def Wtable():
 out=defaultdict(set)
 classes=defaultdict(list)
 for x,y in product(range(81),range(81)):
  for h in [(x,y), (x-81,y),(x+81,y)]:
   if not nm(h) or not nm(plus(h,(1,0))):continue
   r=C(h)
   s=C(plus(h,(1,0)))
   for a,b in [(r,s),(neg(r),add(s,neg(r)))]:
    t=add(a,b)
    out[t].add(a)
 for t in allvec:out[t].update([(0,0,0,0),t,neg(t)])
 return out
def Wpair(x,y):
 return (pair(x[2:],y[:2])-pair(y[2:],x[:2]))%3
def sub(x,y):return add(x,neg(y))
W=Wtable()
if __name__=='__main__':
 print(C((3,0)),C((4,0)),C((-1,1)),C((-26,6)),Counter(len(e) for e in W.values()))
 for c in allvec:
  if c>neg(c):continue
  if W[c]==W[neg(c)]:
   print(c,' '.join(''.join(map(str,j)) for j in sorted(W[c])))
