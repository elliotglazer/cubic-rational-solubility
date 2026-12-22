from itertools import product
from collections import Counter,defaultdict
F=range(3)
vec=list(product(F,repeat=2))
zero=(0,0)
def add(*a):return tuple(sum(v)%3 for v in zip(*a))
def neg(a):return tuple((-x)%3 for x in a)
def vsq(x):
 i=0
 while x%3==0:
  assert x
  x//=3;i+=1
 return i,x
def cls(x):
 e,x=vsq(x)
 return (e%3,{1:0,4:1,7:2,8:0,5:1,2:2}[x%9])
def pair(w,x):
 return sum(a*b for a,b in zip(w,x))%3
def mul(a,b):
 x,y=a;u,v=b
 return (x*u-3*y*v,x*v+y*u)
def conj(a):return a[0],-a[1]
def nm(a):return a[0]**2+3*a[1]**2
def anti(a):
 x,y=a
 while x%3==0 and y%3==0:
  x//=3;y//=3
 if x%3==0:return anti((y,-x//3))
 return y*pow(x,-1,9)%9
# anti-invariant cube coordinate for beta^i*zeta^j where beta=(1+3j)/(1-3j)
anti_table={}
for i,j in vec:
 a=(1,0)
 for _ in range(i):a=mul(a,(-26,6))
 for _ in range(j):a=mul(a,(-1,1))
 anti_table[anti(a)]=(i,j)
def gam(a):return anti_table[anti(mul(conj(a),conj(a)))]
def ax(c):
 if c==(0,0):return 0
 return (1,2,1)[c[0]]
def X(c,t):return not any(c) or ax(t)==2 or (ax(t)==1 and (c==t or c==neg(t)))
def Y(g,m):return not any(g) or ax(m)==0 or (ax(m)==1 and not pair(g,m))
def explore():
 choices=defaultdict(dict)
 U=(2,0)
 for i in range(6):
  for j in range(81):
   a=(1,j) if not i%2 else (3*j,1)
   w=gam(a)
   if i>=2:continue
   den=nm(a);B=mul(conj(a),conj(a))
   for num,r in [(z,1) for z in range(2,244)]+[(z,3) for z in range(1,81) if z%3]:
    # H=(m²-1)/(1+mB)
    p=(r*den+num*B[0],num*B[1])
    if not nm(p):continue
    H=mul((den*(num*num-r*r)*r*r,0),conj(p))
    H=mul(H,(nm(p)**2,0))
    C=neg(cls(nm(H)));G=gam(H)
    if C[0] or not C[1]:continue
    if pair(G,C) or (pair(w,C)+pair(G,U))%3:continue
    M=add(C,cls(num*r*r));M0=add(M,U)
    if not Y(G,M0):continue
    rx=pair(w,cls((num+r)*r*r));ry=pair(w,cls((num-r)*r*r))
    # Q3 norm(-3) character unit mod3
    qsign=tuple(int(vsq(z*r)[1]%3==2) for z in (num+r,num-r,2*r,2*num))
    for u in vec:
     T=add(M,neg(u))
     if not X(C,T):continue
     key=(C,G,T,M0,rx,ry,qsign)
     choices[w,u][key]=(a,num,r)
 return choices
if __name__=='__main__':
 print(anti_table)
 cho=explore()
 for w in vec:
  for u in vec:
   Xs=cho[w,u]
   out=Counter((ax(T),ax(M0)) for C,G,T,M0,rx,ry,sg in Xs)
   print(w,u,' '.join('%s:%d'%(''.join(map(str,k)),v) for k,v in sorted(out.items())))
