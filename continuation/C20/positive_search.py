"""Search small local auxiliary fields for the second sign at three."""
from functools import lru_cache
import itertools
from isolated_rank import rank, ker, times, rker
# pi^6 +3(1−2i)pi^4−3pi^2+3=0, i²=−1; coefficients mod 9
# Reduction by 3=−π⁶+3π²−3(1−2i)π⁴.
prec=10
@lru_cache(None)
def ds(k):return tuple(k//9**j%9 for j in range(prec))
K=range(9)
def rs(a,b):return a%3+3*(b%3)
def red(x,y):
 for j in range(prec):
  a,x[j]=divmod(x[j],3)
  b,y[j]=divmod(y[j],3)
  if j+2<prec:x[j+2]+=3*a;y[j+2]+=3*b
  if j+4<prec:x[j+4]-=3*(a+2*b);y[j+4]-=3*(b-2*a)
  if j+6<prec:x[j+6]-=a;y[j+6]-=b
 return sum((a+3*b)*9**j for j,(a,b) in enumerate(zip(x,y)))
@lru_cache(200000)
def add(x,y):
 X=ds(x);Y=ds(y)
 return red([a%3+b%3 for a,b in zip(X,Y)],[a//3+b//3 for a,b in zip(X,Y)])
def plus(*xx):
 a=0
 for t in xx:a=add(a,t)
 return a
@lru_cache(None)
def neg(x):return red([-t%3 if False else -(t%3) for t in ds(x)],[-(t//3) for t in ds(x)])
def sub(x,y):return add(x,neg(y))
@lru_cache(200000)
def mul(x,y):
 if x>y:return mul(y,x)
 a=[0]*prec;b=[0]*prec
 for j,s in enumerate(ds(x)):
  if not s:continue
  for n,t in enumerate(ds(y)[:prec-j]):
   if not t:continue
   a[j+n]+=s%3*(t%3)-s//3*(t//3)
   b[j+n]+=s%3*(t//3)+s//3*(t%3)
 return red(a,b)
def mt(*x):
 a=1
 for t in x:a=mul(a,t)
 return a
def cb(x):return mul(x,mul(x,x))
@lru_cache(40000)
def inv(x):
 assert x%9
 t=x%9
 y=mt(*([t]*7))
 for j in range(4):y=mul(y,sub(2,mul(x,y)))
 assert mul(x,y)==1
 return y
def div(x,y):return mul(x,inv(y))
def num(n):return red([n]+[0]*(prec-1),[0]*prec)
pi=9
I=3
la=div(sub(pi**3,mt(num(3),I,pi)),1+pi**2)
assert mul(la,la)==num(-3)
th=sub(1,mul(I,la//pi))
assert cb(th)==sub(1,mul(num(3),I))
a=sub(num(5),I)
assert mul(a,sub(a,1))==1
e1=1;e2=I
def inv3res(x):return cb(x%9)%9
gr=[1,2,4,5,7,8,9]
@lru_cache(50000)
def cl(x):
 assert x
 v=0
 while x%9==0:v+=1;x//=9
 y=x%9
 x=div(x,cb(inv3res(y)))
 out=[v%3]
 for j in range(1,prec):
  t=ds(x)[j]
  if j%3==0 and j<9:
   if t:x=div(x,cb(1+inv3res(t)*pi**(j//3)))
  else:
   if j==9:
    out.append(t%3)
    break
   u,b=t%3,t//3
   out.extend((u,b))
   for root,m in [(1,u),(I,b)]:
    for _ in range(m):x=div(x,1+root*pi**j)
  assert x%pi**(j+1)==1
 return tuple(out)
zer=(0,)*14
n=(0,)*13+(1,)
assert cl(a)==zer
def va(*rows):return tuple(sum(v)%3 for v in zip(*rows))
def vm(m,v):return tuple(m*t%3 for t in v)
def G(t):return mt(t,sub(t,1),sub(t,a),sub(t,a))
def Gd(t):return mul(sub(t,a),add(mul(sub(add(t,t),1),sub(t,a)),mt(2,t,sub(t,1))))
def Q(t):return mul(t,sub(t,1))
def Qd(t):return sub(mul(2,t),1)
def solve(t,y,F,Fd):
 for _ in range(4):t=add(t,div(sub(y,F(t)),Fd(t)))
 assert F(t)==y
 return t
def bas(M):return rker(M)[0] if M else []
def row(t,cs):
 # Near zero individually [t] is known by equation, near one similarly
 b=cl(sub(t,a))
 if t%9==0:
  y=cl(sub(t,1));x=vm(-1,va(cs,y,b,b))
 else:
  x=cl(t)
  if t%9==1:y=vm(-1,va(cs,x,b,b))
  else:y=cl(sub(t,1))
 return va(b,b,vm(-1,x),vm(-1,y))+va(x,vm(-1,y))
def go(C,depth,verbose=False):
 cs=cl(C);iu=inv(C)
 E=[n,cs]
 L=[n+zer,zer+n,cs+zer,zer+cs]
 for j in [3,6,9]:
  for z in [1,I,4,5,7,8,2,6][:depth]:
   y=mul(iu,cb(z)*pi**j%pi**prec)
   t=solve(0,y,Q,Qd)
   E.append(cl(sub(t,1)))
   for start in [0,1]:
    t=solve(start,y,G,Gd)
    L.append(row(t,cs))
   u=0
   for _ in range(4):u=mt(mul(cb(z),C)*pi**j%pi**prec,sub(1,u),sub(1,mul(a,u)),sub(1,mul(a,u)))
   x=cl(sub(1,u));b=cl(sub(1,mul(a,u)))
   L.append(va(b,b,vm(-1,x))+vm(-1,x))
 for v in range(2,9):
  for F,Fd,mixed in [(Q,Qd,False),(G,Gd,True)]:
   if F(v)%9==0 or Fd(v)%9==0:continue
   z0=inv3res(mul(F(v),C))
   for s in [0,pi,pi*I,pi**2,pi**2*I,pi*4,pi*2,pi*6][:depth]:
    t=solve(v,mul(cb(add(z0,s)),iu),F,Fd)
    if mixed:L.append(row(t,cs))
    else:E.append(cl(t))
 E=bas(E);L=bas(L)
 def data():
  e=ker([v[14:] for v in L]);f=ker([v[:14] for v in L])
  pe=[times(v,L)[:14] for v in e]
  pf=[times(v,L)[14:] for v in f]
  g=ker([v[14:] for v in L]+E)
  G=[times(v,L+[(zer+u) for u in E])[:14] for v in g]
  return (len(E),len(L),len(pe),len(pf),rank(E+pe)-len(E),rank(E+pf)-len(E),rank(E+G)-len(E),rank(E+pe+pf)-rank(E+pf))
 ans=data()
 if verbose:
  print('C',cs,'ans',ans)
  for tag,M in [('E',E),('L',L)]:
   print(tag)
   for v in M:print(''.join(map(str,v[:14])),''.join(map(str,v[14:])))
 return ans
if __name__=='__main__':
 for j in [1,2,4,5,7,8,9]:
  for u in [1,I,4]:
   C=1+u*pi**j
   print(j,u,go(C,3),flush=True)
