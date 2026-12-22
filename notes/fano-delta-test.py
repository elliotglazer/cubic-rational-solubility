# Diagnostic, to be used with fano-delta-test.md
# Python3.14, no third-party libraries

from functools import lru_cache
class Ring:
 def pw(f,a,n):
  if n<0:return f.pw(f.inv(a),-n)
  y=f.one
  while n:
   if n&1:y=f.mul(y,a)
   n>>=1
   if n:a=f.mul(a,a)
  return y
 def sq(f,a):return f.mul(a,a)
 def cb(f,a):return f.mul(f.mul(a,a),a)
 def plus(f,a,n):return f.add(a,f.one,n)
 def const(f,m):return f.tm(f.one,m)
 def dif(f,a,b):return f.add(a,b,-1)
 def inv(f,a):
  c=f.res(a)
  if c==0:raise ValueError("inverse of nonunit")
  x=f.const(1 if c==1 else -1)
  for _ in range((f.e*f.q).bit_length()):x=f.mul(x,f.tm(f.plus(f.mul(a,x),-2),-1))
  return x
 def ratio(f,a,b):
  i=f.v(b)
  return f.mul(f.shr(a,i),f.inv(f.shr(b,i)))
 def shr(f,a,n=1):
  for _ in range(n):a=f.divpi(a)
  return a
 def digit(f,a,n):return f.res(f.shr(a,n))
 @lru_cache(None)
 def p(f,n):return f.pw(f.pi,n)
 def sqrt(f,a):
  v=f.v(a)
  if v==f.e*f.q:return f.zero
  if v%2: raise ValueError("odd valuation square")
  b=f.shr(a,v)
  if f.res(b)!=1:raise ValueError("nonsquare")
  x=f.one;h=(f.M+1)//2
  for _ in range((f.e*f.q).bit_length()):
   x=f.tm(f.mul(x,f.plus(f.mul(f.sq(x),b),-3)),-h)
  return f.mul(f.p(v//2),f.mul(x,b))
 def sig(f,a):
  t=f.res(a)
  if not t:raise ValueError("signature of non-unit")
  return 1 if t==1 else -1
 def cubeunit(f,a,target=None):
  x=f.const(f.sig(a));b=f.tm(a,f.sig(a))
  while True:
   d=f.v(f.plus(b,-1))
   if d>=f.m or d%3 or (target!=None and d>=target):return x,b,d
   c=f.digit(f.plus(b,-1),d)
   r=f.plus(f.tm(f.p(d//3),c),1)
   x=f.mul(x,r); b=f.mul(b,f.inv(f.cb(r)))
 def cbrt(f,a):
  v=f.v(a)
  if v%3:raise ValueError("non-cube valuation")
  x,b,d=f.cubeunit(f.shr(a,v))
  if d<=f.m:raise ValueError(("noncube",v,d))
  for j in range((f.e*f.q).bit_length()):
   b=f.ratio(f.shr(a,v),f.cb(x))
   c=f.plus(b,-1)
   if f.v(c)>=(f.q-2)*f.e:break
   x=f.mul(x,f.plus(f.ratio(c,f.const(3)),1))
  return f.mul(x,f.p(v//3))
 @lru_cache(None)
 def gr(f,j):
  g=f.plus(f.p(j),1)
  if j%3==0 and j!=f.m:g=f.cb(f.plus(f.p(j//3),1))
  return f.inv(g)
 def coord(f,a):
  a=f.tm(a,f.sig(a));z=[]
  while True:
   x=f.plus(a,-1);j=f.v(x)
   if j>f.m:return tuple(z)
   c=f.digit(x,j)
   if j%3 or j==f.m:z.append(j if c==1 else -j)
   a=f.mul(a,f.gr(j) if c==1 else f.sq(f.gr(j)))
 def ur(f,a):
  t=f.coord(a)
  return ((f.m in t)-(-f.m in t))*f.asval
 def hil(f,a,b):
  i=f.v(a);j=f.v(b)
  a=f.shr(a,i); b=f.shr(b,j)
  x=f.tm(a,f.sig(a));y=f.tm(b,f.sig(b))
  s=i*f.ur(y)-j*f.ur(x)
  return (s+f.hilmain(x,y))%3
 def hilmain(f,x,y):
  s=0
  while True:
   a=f.plus(x,-1);b=f.plus(y,-1)
   i=f.v(a);j=f.v(b)
   if i+j>f.m:return s%3
   if i<j:return (s-f.hilmain(y,x))%3
   u=f.ratio(f.shr(a,i),y)
   x=f.tm(u,f.sig(u))
   y=f.plus(f.ratio(f.mul(a,b),f.add(a,y)),1)
   s+=i*f.ur(y)

class Base(Ring):
 def __init__(f,e,L,A=1,q=9):
  f.e=e;f.L=L;f.A=A;f.m=e*3//2;f.q=q;f.M=3**q
  f.zero=(0,)*e;f.one=(1,)+(0,)*(e-1);f.pi=(0,1)+(0,)*(e-2)
  f.d=f.plus(f.tm(f.p(L),A),1)
  f.lam=f.mul(f.p(e//2),f.sqrt(f.inv(f.d)))
  f.zeta=f.tm(f.plus(f.lam,1),-(f.M+1)//2)
  f.asval=f.res(f.ratio(f.p(f.m),f.cb(f.plus(f.zeta,-1))))
  assert f.v(f.plus(f.sq(f.lam),3))>3*e
 def tm(f,a,n):return tuple((n*i)%f.M for i in a)
 def res(f,a):return a[0]%3
 def add(f,a,b,n=1):return tuple((x+n*y)%f.M for x,y in zip(a,b))
 def mul(f,a,b):
  e=f.e;v=[0]*(2*e-1)
  for i,c in enumerate(a):
   if c:
    for j,r in enumerate(b):
     if r:v[i+j]+=c*r
  for i in range(e*2-2,e-1,-1):
   t=3*v[i]
   v[i-e]-=t;v[i-e+f.L]-=f.A*t
  return tuple(x%f.M for x in v[:e])
 def divpi(f,a):
  r=a[0]//3
  if a[0]%3:raise ValueError('unit shifted')
  b=list(a[1:])+[(-r)%f.M]
  b[f.L-1]=(b[f.L-1]-3*f.A*r)%f.M
  return tuple(b)
 def v(f,a):
  m=f.q*f.e
  for i,c in enumerate(a):
   if c:
    j=i
    while c%3==0:c//=3;j+=f.e
    if j<m:m=j
  return m

class Ext(Ring):
 def __init__(f,D,rad):
  f.e=3*D.e;f.q=D.q-1;f.M=D.M;f.m=3*D.m;f.D=D
  f.zero=(D.zero,)*3;f.one=(D.one,D.zero,D.zero);f.pi=(D.zero,D.one,D.zero)
  v=D.v(rad)
  assert v%3==0
  c,b,j=D.cubeunit(D.shr(rad,v))
  assert j%3 and j<D.m
  t,u=D.plus(b,-1),(j+1)//3
  if j%3==1:
   f.coe=(D.shr(t,3*u),D.shr(D.const(-3),2*u),D.shr(D.const(-3),u))
  else:
   f.coe=(D.ratio(D.p(3*u),t), D.ratio(D.tm(D.p(2*u),3),t),D.ratio(D.tm(D.p(u),3),t))
  assert D.v(f.coe[0])==1 and min(map(D.v,f.coe))==1
  f.C0=D.inv(D.divpi(f.coe[0]))
  y=f.inject(D.p(u))
  y=f.mul(y,f.pi) if j%3==1 else f.divpi(y)
  f.root=f.mul(f.inject(D.mul(c,D.p(v//3))),f.plus(y,1))
  assert f.v(f.dif(f.cb(f.root),f.inject(rad)))>4*f.e
  f.lam=f.inject(D.lam);f.zeta=f.inject(D.zeta)
  f.asval=f.res(f.ratio(f.p(f.m),f.cb(f.plus(f.zeta,-1))))
 def inject(f,x):return (x,f.D.zero,f.D.zero)
 def res(f,a):return f.D.res(a[0])
 def tm(f,a,n):return tuple(f.D.tm(v,n) for v in a)
 def add(f,a,b,n=1):return tuple(f.D.add(x,y,n) for x,y in zip(a,b))
 def divpi(f,a):
  D=f.D
  r=D.mul(D.divpi(a[0]),f.C0)
  return (D.dif(a[1],D.mul(f.coe[1],r)),D.dif(a[2],D.mul(f.coe[2],r)),r)
 def v(f,a):return min(3*f.D.v(x)+i for i,x in enumerate(a))
 def mul(f,a,b):
  D=f.D
  r=[D.zero]*5
  for i,x in enumerate(a):
   if x!=D.zero:
    for j,y in enumerate(b):
     if y!=D.zero:r[i+j]=D.add(r[i+j],D.mul(x,y))
  for i in (4,3):
   if r[i]!=D.zero:
    for j,k in enumerate(f.coe):r[i+j-3]=D.add(r[i+j-3],D.mul(k,r[i]))
  return tuple(r[:3])

def epadd(f,U,P,Q):
 if P==None:return Q
 if Q==None:return P
 x,y=P;u,v=Q
 if x==u or f.v(f.dif(x,u))>3*f.e:
  # equal or opposite
  if f.v(f.add(U,f.add(y,v)))>3*f.e:return None
  m=f.ratio(f.tm(f.sq(x),3),f.add(U,y,2))
 else:
  m=f.ratio(f.dif(y,v),f.dif(x,u))
 X=f.dif(f.sq(m),f.add(x,u));Y=f.dif(f.mul(m,f.dif(x,X)),f.add(U,y))
 assert f.v(f.dif(f.cb(X),f.mul(Y,f.add(Y,U))))>3*f.e
 return X,Y
def psi_pt(f,U,alpha):
 # Product of classes by addition. If final addition has vertical
 # singularity use the negative input; none needed in current trials.
 coeff=[]
 def addpt(P):
  x,y=P
  z=f.coord(y)
  u=tuple(sum(1 if i>0 else -1 for i in z if abs(i)==j)%3 for j in range(f.m+1))
  coeff.append((u,P))
 addpt((f.zero,f.tm(U,-1)))
 for i in range(1,f.e//2+1):
  x=f.p(i); c=f.sqrt(f.add(f.sq(U),f.cb(x),4))
  y=f.tm(f.add(U,f.tm(c,f.sig(c)*f.sig(U))),-(f.M+1)//2)
  addpt((x,y))
 B={}
 for h,(u,P) in enumerate(coeff):
  p=tuple(1 if j==h else 0 for j in range(len(coeff)))
  for j in range(f.m+1):
   if not u[j]:continue
   if j not in B:
    if u[j]==2:u=tuple(-x%3 for x in u);p=tuple(-x%3 for x in p)
    B[j]=u,p;break
   v,q=B[j];p=tuple((x-u[j]*y)%3 for x,y in zip(p,q));u=tuple((x-u[j]*y)%3 for x,y in zip(u,v))
 target=f.coord(alpha)
 t=tuple(sum(1 if i>0 else -1 for i in target if abs(i)==j)%3 for j in range(f.m+1))
 p=(0,)*len(coeff)
 for j in range(f.m+1):
  if not t[j]:continue
  v,q=B[j];p=tuple((x+t[j]*y)%3 for x,y in zip(p,q));t=tuple((x-t[j]*y)%3 for x,y in zip(t,v))
 assert not any(t)
 P=None;scale=f.one; adjusted=0
 for i in range(1,len(coeff)+1):
  k=p[i%len(coeff)]
  if not k:continue
  x,y=coeff[i%len(coeff)][1]
  y=f.tm(f.add(U,y),-1) if k==2 else y
  if P and f.res(P[1])!=f.res(y):
   xx,yy=P;P=epadd(f,U,P,(f.zero,f.tm(U,-1) if f.res(yy) else f.zero))
   adjusted+=-1 if f.res(yy) else 1
  P=epadd(f,U,P,(x,y))
 if adjusted%3:
  x,y=P; z=f.tm(U,-1) if adjusted%3==1 else f.zero
  if f.res(y)!=f.res(z):
   # projective input to formal group
   m=f.dif(y,z)
   X=f.dif(f.sq(m),f.cb(x));Y=f.dif(f.mul(m,f.dif(f.cb(x),X)),f.mul(f.cb(x),f.add(U,y)))
   P=(X,Y);scale=x
  else:P=epadd(f,U,P,(f.zero,z))
 return P,p,scale
def lower(f,U,alpha,verbose=False):
 D=f.D
 (x,y),p,scale=psi_pt(D,U,alpha)
 if verbose:print("epoint",p,D.v(x),D.v(y),flush=True)
 s=1
 if D.v(y):
  s=-1;y=D.tm(D.add(y,U),-1)
 assert D.v(y)==0
 if D.v(x)>3*D.e:return f.pw(f.mul(f.zeta,f.inject(U)),s)
 a=alpha if s==1 else D.inv(alpha)
 A=f.mul(f.pw(f.root,s),f.inject(D.cbrt(D.ratio(y,a))))
 B=f.ratio(f.inject(x),A)
 Y=f.mul(f.inject(U),f.ratio(f.dif(f.mul(f.sq(f.zeta),B),f.mul(f.zeta,A)),f.dif(B,A)))
 if D.v(scale):
  # Y(Q) old quotient may be nonunit. Normalize by cubes.
  j=f.v(Y);assert j%3==0;Y=f.shr(Y,j)
 assert f.v(Y)==0
 return Y if s==1 else f.inv(Y)
def getpair(e,L,A=1):
 D=Base(e,L,A);v=D.tm(D.zeta,-1);d=D.lam
 k=D.e//6
 d0=D.shr(d,3*k)
 # c = lambda /pi^(3k) = d0, instead of d
 F,G=Ext(D,d0),Ext(D,v)
 w=F.mul(F.root,F.inject(D.p(k)))
 b=F.ratio(F.add(F.dif(F.inject(v),F.mul(F.zeta,w)),F.sq(w)),F.inject(D.dif(D.mul(D.sq(D.zeta),v),D.zeta)))
 a=G.mul(G.root,G.plus(G.root,1))
 assert F.v(b)==0
 return D,F,G,d0,v,b,a
def hcalc(C,cs,verbose=False):
 D,F,G,d0,v,b,a=C
 U0,V0=D.inv(d0),d0
 u0=lower(F,U0,d0,verbose);v0=lower(G,V0,v,verbose)
 R=D.one
 for j in cs:R=D.mul(R,D.pw(D.plus(D.p(abs(j)),1),1 if j>0 else -1))
 U,V=D.mul(U0,R),D.mul(V0,R)
 u=lower(F,U,d0,verbose);z=lower(G,V,v,verbose)
 x=F.ratio(u,u0);y=G.ratio(z,v0)
 if verbose:print('lower',F.coord(x),G.coord(y),flush=True)
 s=F.hil(b,x);t=G.hil(a,y)
 print(D.e,D.L,cs,s,t,(s+t)%3,flush=True)

if __name__=='__main__':
 for e,L,cs in [(6,1,(7,8,-9)),(18,4,(19,23)),(18,5,(20,))]:
  C=getpair(e,L)
  hcalc(C,cs,True)
 
