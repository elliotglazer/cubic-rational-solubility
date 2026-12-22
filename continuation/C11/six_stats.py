from six_one import *
import six_one
from functools import lru_cache
six_one.rank=rank=lru_cache(None)(rank)
def load_result(name='six_restrict.dat'):
 T=sorted(six_one.enum());r=[]
 for ix,row in enumerate(open(name)):
  i,a,b,c,n,m,d,h,*v=map(int,row.split())
  assert ix==i and len(v)==n*h
  l,p,g=T[i]
  r.append((l,p,g,(a,b,c),n,m,d,[v[j*n:(j+1)*n] for j in range(h)]))
 assert len(r)==len(T)
 return r
def summary2(r):
 print('initial',len(r),'N',Counter(t[5] for t in r),'before centre',Counter(t[6] for t in r))
 print('kernel',Counter(len(t[-1]) for t in r))
 t=[a for a in r if a[-1]]
 print('total',len(t),'vectors',len(set(z[0] for z in t)),'rank',Counter(rank(z[0]) for z in t),'k',Counter(z[1][0] for z in t))
 for k in sorted(set(z[1][0] for z in t)):
  v=[z for z in t if z[1][0]==k]
  print(k,len(v),min(z[2] for z in v),max(z[2] for z in v),Counter(len(z[-1]) for z in v))
if __name__=='__main__':
 r=load_result()
 summary2(r)
 print('low k')
 for l,p,g,b,n,m,h,V in r:
  if p[0]<=6 and V:print(l,p,g,b,V)
