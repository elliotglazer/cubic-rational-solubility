"""Critical graph in the second residue case, k=F_9."""
from itertools import product
from isolated_rank import ker, times, rank
from positive import add as za, sub as zs, mul as zm, red
K=list(product(range(3),repeat=2))
def mul(*x):
 v=(1,0)
 for y in x:v=red(zm(v,y))
 return v
def add(*x):
 v=(0,0)
 for y in x:v=red(za(v,y))
 return v
def neg(x):return tuple(-t%3 for t in x)
def sub(x,y):return add(x,neg(y))
def inv(x):
 assert x!=(0,0)
 return mul(*([x]*7))
def cb(x):return mul(x,x,x)
def R(g,c,t,B):
 u=inv(c)
 return add(cb(mul(inv(g),u,B)),mul(t,u,B),mul(g,u,cb(B)))
one=(1,0);zero=(0,0);i=(0,1)
g1=add(one,i);g2=sub(one,i);gs=neg(one)
l1=(one,neg(g1));l2=(neg(one),neg(g2))
def coords(u,v):
 return sub(u,v),neg(add(mul(u,g1),mul(v,g2)))
def diff(c,t):
 M=[]
 for x,y in [(one,zero),(i,zero),(zero,one),(zero,i)]:
  # x = u-v, y = -g1 u-g2 v => u=y-g2 x, v=y+g1 x
  u,v=sub(y,mul(g2,x)),add(y,mul(g1,x))
  assert coords(u,v)==(x,y)
  e,f=coords(R(g1,c,t,u),R(g2,c,t,v))
  M.append(sub(e,R(gs,c,sub(t,one),x))+sub(f,R(gs,c,sub(t,one),y)))
 return M
def vcheck(M):
 e,f=M[:2],M[2:]
 E=ker([r[2:] for r in e]);F=ker([r[:2] for r in f])
 pe=[times(x,e)[:2] for x in E]
 pf=[times(x,f)[2:] for x in F]
 P=[v[2:] for v in M]
 G=[times(x,M)[:2] for x in ker(P)]
 return len(E),rank(pe),len(F),rank(pf),rank(G),rank(P),rank(pe+P)
if __name__=='__main__':
 from collections import Counter
 stats=Counter()
 for c in K[1:]:
  for t in K:
   M=diff(c,t)
   v=vcheck(M)
   if not stats[v]:print(c,t,v,M)
   stats[v]+=1
 print(stats)
