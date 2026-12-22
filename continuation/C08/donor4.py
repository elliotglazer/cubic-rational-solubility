# Test of C27's middle map, over F=Q_3(a,i), a^4=3 and i^2=-1.
from itertools import product
from functools import lru_cache
m=4
MOD=3**15
def vv(x):
 if not x:return 100
 v=0
 while not x%3:v+=1;x//=3
 return v
class F(tuple):
 def __new__(cls,*v):
  if len(v)==1 and type(v[0])==cls:return v[0]
  return tuple.__new__(cls,((v[n] if n<len(v) else 0)%MOD for n in range(2*m)))
 def __add__(x,y):
  if isinstance(y,int):return F(x[0]+y,*x[1:])
  if type(y)!=F:return NotImplemented
  return F(*(i+j for i,j in zip(x,y)))
 __radd__=__add__
 def __neg__(x):return F(*(-i for i in x))
 def __sub__(x,y):return x+(-y)
 def __rsub__(x,y):return (-x)+y
 def __mul__(x,y):
  if isinstance(y,int):return F(*(y*i for i in x))
  if type(y)!=F:return NotImplemented
  w=[0]*(2*m)
  for i,b in enumerate(x):
   if not b:continue
   for j,c in enumerate(y):
    if not c:continue
    k=i%m+j%m; l=i//m+j//m
    w[k%m+(l%2)*m] += b*c*(3 if k>=m else 1)*(-1 if l>=2 else 1)
  return F(*w)
 __rmul__=__mul__
 def __pow__(x,k):
  if k<0:return x.inv()**(-k)
  if k==0:return F(1)
  if k==1:return x
  y=x**(k//2)
  return y*y if k%2==0 else y*y*x
 def __repr__(x):return str(tuple(i if 2*i<MOD else i-MOD for i in x))
 def val(x):return min(i%m+m*vv(a) for i,a in enumerate(x))
 def res(x):return x[0]%3+3*(x[m]%3)
 def cc(x):return F(*x[:m],*(-v for v in x[m:]))
 def inv(x):
  assert x.res()
  b=x**7
  for _ in range(7):b=b*(2-x*b)
  assert b*x==F(1)
  return b
 def div(x,j=1):
  for _ in range(j):
   assert x.res()==0
   x=F(*x[1:m],x[0]//3,*x[m+1:],x[m]//3)
  return x
a=F(0,1)
i=F(0,0,0,0,1)
one=F(1)
C=1+a**5
zeta=(i*a**2-1)*F(2).inv()
def lift(r):return F(r%3)+i*(r//3)
def monogenic(BASE,prime,coefs):
    # t^3 = c0 + c1 t + c2 t² with c0=prime*unit
    c0,c1,c2=coefs
    assert c0.val()==1 and c1.val()>=1 and c2.val()>=1
    inv=c0.div().inv()
    def base(x):return x if type(x)==BASE else BASE(x)
    class Ext(tuple):
        def __new__(cls,*s):
            return tuple.__new__(cls,tuple(base(s[i] if i<len(s) else 0) for i in range(3)))
        def __add__(x,y):
            if type(y)!=Ext:y=Ext(y)
            return Ext(*(i+j for i,j in zip(x,y)))
        __radd__=__add__
        def __neg__(x):return Ext(*(-i for i in x))
        def __sub__(x,y):return x+(-y)
        def __rsub__(x,y):return (-x)+y
        def __mul__(x,y):
            if type(y)!=Ext:
                return Ext(*(i*y for i in x))
            w=[base(0)]*5
            for i,b in enumerate(x):
                for j,h in enumerate(y):w[i+j]+=b*h
            for i in range(4,2,-1):
                w[i-3]+=c0*w[i]
                w[i-2]+=c1*w[i]
                w[i-1]+=c2*w[i]
            return Ext(*w[:3])
        __rmul__=__mul__
        def __pow__(x,k):
            if k<0:return x.inv()**(-k)
            if k==0:return Ext(1)
            if k==1:return x
            p=x**(k//2);q=p*p
            return q if k%2==0 else q*x
        def val(x):return min(3*b.val()+i for i,b in enumerate(x))
        def res(x):return x[0].res()
        def div(x,j=1):
            for _ in range(j):
                t=x[0].div()*inv
                x=Ext(x[1]-t*c1,x[2]-t*c2,t)
            return x
        def inv(x):
            assert x.res()
            b=x**7
            for _ in range(10):b=b*(2-x*b)
            assert b*x==Ext(1)
            return b
    return Ext,Ext(0,1)
# For Z^3=1+a^5, theta=a²/(Z-1), theta³=a+3/a theta+3/a³ theta²
D,rho=monogenic(F,a,(a,a**3,a))
Z=1+D(a**2).div()
assert (Z**3-C).val()>100
def lead(x,p=a):
 e=m if p==a else 3*m
 P=type(p)
 v=x.val()
 if v%3:return 0,(v%3,0)
 x=x.div(v)
 y=P(lift(x.res())**3)
 while True:
  r=x-y**3;n=r.val()
  if n>3*e//2:return 100,(0,0)
  if n%3:
   t=(r.div(n)*x.inv()).res()
   return n,(t%3,t//3)
  if n==3*e//2:
   b=P(lift((r.div(n)*x.inv()).res()))
   k=P(3).div(e)
   if any((b-lift(q)**3-k*lift(q)).res()==0 for q in range(9)):return 100,(0,0)
   # Find rank-one projection annihilating image
   u,v=b.res()%3,b.res()//3
   for r0 in (1,3):
    h=(P(lift(r0)**3)+k*lift(r0)).res()
    if h:return n,((u*(h//3)-v*(h%3))%3,0)
   assert False
  y=y+P(lift(r.div(n).res())**3)*p**(n//3)
def ratio(x,y,p=a):
 r=x.val();s=y.val()
 return x.div(r)*y.div(s).inv()*p**((r-s)%3)
def insert(t,x,p=a,trace=False):
 info=[]
 while True:
  n,(r,s)=lead(x,p)
  if not r+s:return -1,info
  key=(n,int(not r))
  if key not in t:
   t[key]=(x,r or s)
   return key,info
  y,c=t[key]
  z=(-c*(r or s))%3
  info.append((key,z));x=x*y**z
def points(sign):
 b=C**sign
 H=zeta
 for _ in range(7):H=H-(H*(1+H)+b).div(2)*(2*H+1).div(2).inv()
 yield H,Z**sign,("zeta",)
 for r in range(9):
  if r==1:continue
  H0=lift(r)
  v0=lift((-H0*(1+H0)).res())**3
  for k,l in product(range(9),range(2)):
   V=v0+a**(l+1)*lift(k)
   if V.val()>10:continue
   H=H0
   for _ in range(6): H=H-(H*(1+H)+b*V**3)*(2*H+1).inv()
   assert (H*(1+H)+b*V**3).val()>30
   yield H,Z**sign*V,(r,k,l)
def fR(H,z):
 assert (z**3+H*(1+H)).val()>80
 x=(zeta**2-zeta)*H+(1-zeta)-3*zeta*z
 y=(zeta**2-1)*(-1-H)
 return ratio(x,D(y),rho)
def basis(sign):
 t={};P=[]
 for H,V,idx in points(sign):
  if not H.res():continue
  n,_=insert(t,H)
  if n==-1:continue
  print('P',sign,n,idx,lead(H))
  P.append((H,V,idx))
  if len(P)==5:return P
 print("short",len(P));return P
if __name__=='__main__':
 X=basis(1)
 Y=basis(-1)
if __name__=='__main__':
 W={}
 for H,_,q in X:print("input",q,insert(W,H))
 V={}
 for H,_,q in X:print("L",q,insert(V,D(H),rho))
 for (P,p,i1),(Q,q,i2) in zip(X,Y):
  print("top mismatch",i1,i2,lead(ratio(P,Q)))
  print("middle",insert(V,fR(P,p)*fR(Q,q),rho))
