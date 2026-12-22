from itertools import product
from functools import lru_cache
# a+bλ+ci+dλi mod λ⁴
N=9
def r(a,b=0,c=0,d=0):
 return (a%N,b%N,c%N,d%N)
def neg(x): return r(*(-v for v in x))
def add(x,y): return r(*(a+b for a,b in zip(x,y)))
def mul(x,y):
 a,b,c,d=x
 p,q,s,t=y
 return r(a*p-c*s+3*(b*q-d*t),a*q+b*p-c*t-d*s,a*s+c*p+3*(b*t+d*q),a*t+b*s+c*q+d*p)
def powr(x,k):
 if k==0:return r(1)
 if k==1:return x
 if k%2:return mul(x,powr(x,k-1))
 y=powr(x,k//2);return mul(y,y)
def conj(x):
 a,b,c,d=x;return r(a,b,-c,-d)
def inv(x):
 return powr(x,8*9-1)
def frac(x,y):return mul(x,inv(y))
units=[x for x in product(range(N),repeat=4) if x[0]%3 or x[2]%3]
cubes={powr(x,3) for x in units}
zeta=r(-5,0,0,5)
beta=frac(r(1,0,0,3),r(1,0,0,-3))
gamma=frac(r(1,0,3),r(1,0,-3))
labels={}
for a,b,c in product(range(3),repeat=3):
 z=mul(powr(zeta,a),mul(powr(beta,b),powr(gamma,c)))
 for w in cubes:
  x=mul(z,w)
  assert x not in labels
  labels[x]=a,b,c
def fclass(x):
 a,b,c,d=x
 assert not(c or d)
 return tuple((t//3,t%3) for t in x[:2])
def ords():
 out={}
 for a,b in product(range(N),repeat=2):
  x=r(a,b,-1)
  cl=labels.get(mul(r(5),x))
  if cl:out.setdefault(cl,[]).append((a,b))
 return out
if __name__=='__main__':
 print('zeta beta gamma',zeta,beta,gamma)
 for k,v in sorted(ords().items()):print(k,v)
ugens=r(1,1),r(4)
funits={mul(powr(ugens[0],i),powr(ugens[1],j)):(i,j) for i,j in product(range(3),repeat=2)}
flabels={}
for u,v in funits.items():
 for c in cubes:
  z=mul(u,c)
  if not(z[2] or z[3]):flabels[z]=v
def lc(a,b):
 if not(a or b):return None
 e=0
 while not a%3:a,b,e=b,a//3,e+1
 return e%3,*flabels[r(a,b)]
def scalar():
 tbl={}
 for a,b in product(range(-81,82),repeat=2):
  if not b and a in (0,-1):continue
  y=lc(a,b); h=lc(a*a+a+3*b*b,(2*a+1)*b)
  tbl.setdefault(h,set()).add(y)
 return tbl
if __name__=='__main__':
 for h,x in sorted(scalar().items()): print(h,len(x),sorted(x)[:4])
