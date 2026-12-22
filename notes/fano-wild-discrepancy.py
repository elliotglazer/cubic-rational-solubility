# Diagnostic used in fano-wild-discrepancy.md. No libraries needed beyond Python 3.14.
import runpy
globals().update({k:v for k,v in runpy.run_path('fano-delta-test.py').items() if not k.startswith('_')})

def basisres(D,F):
 I=[0]+[i for i in range(1,D.m+1) if i%3 or i==D.m]
 def vec(x):
  v=F.v(x)
  r=F.coord(F.shr(x,v))
  return tuple([v%3]+[sum((1 if i>0 else -1) for i in r if abs(i)==j)%3 for j in range(1,F.m+1)])
 def red(v,p):
  for j in range(F.m+1):
   if not v[j]:continue
   if j not in B:
    if v[j]==2:v=tuple(-k%3 for k in v);p=tuple(-k%3 for k in p)
    return v,p,j
   x,y=B[j];p=tuple((k-v[j]*l)%3 for k,l in zip(p,y));v=tuple((k-v[j]*l)%3 for k,l in zip(v,x))
  return v,p,None
 B={}
 for i in I:
  x=D.pi if i==0 else D.plus(D.p(i),1)
  y,p,j=red(vec(F.inject(x)),tuple(int(i==h) for h in I))
  if j!=None:B[j]=y,p
 def dere(x):
  y,p,j=red(vec(x),(0,)*len(I))
  return ('fail',j) if j!=None else tuple((-i if k==1 else i) if i!=0 else ('pi',(-k)%3) for i,k in zip(I,p) if k)
 return dere

def fval(D,a,xi,f,w,reverse=False):
 # Norm f = a, with w^3=a/((1-a)(1-xi^3 a)).
 m=D.mul;b=D.tm;r=D.ratio;h=D.plus(D.add(xi,D.sq(xi)),1);g0=D.plus(m(a,D.add(xi,D.sq(xi))),1)
 g1=D.plus(D.add(xi,m(a,D.sq(xi))),1);z=D.zeta
 A=r(m(m(a,z),D.dif(h,m(m(xi,z),g0))),D.dif(g0,m(m(m(a,xi),z),g1)))
 B=D.dif(g0,m(m(A,D.sq(z)),g1))
 C=D.add(D.dif(m(z,g1),m(A,h)),m(B,D.plus(xi,1)))
 if reverse:A,C=C,A
 vals=[]
 V=f.one
 for j in range(3):
  x=f.mul(w,f.pw(f.zeta,j))
  H=f.add(f.add(f.inject(A),f.mul(f.inject(B),x)),f.mul(f.inject(C),f.sq(x)))
  vals.append(H);V=f.mul(V,H)
 a0=a
 if reverse:a=m(m(D.plus(a,-1), D.plus(m(D.cb(xi),a),-1)),m(D.plus(a,-1),D.plus(m(D.cb(xi),a),-1)));a=D.ratio(a,a0)
 assert f.v(f.dif(V,f.inject(a)))>f.m
 return vals,A,B,C


def getts(D,F,root,U,js):
 out=[]
 for j in js:
  a=D.mul(U,D.p(3*j));u=a
  for _ in range((D.q*D.e)//(3*j)):u=D.mul(a,D.sq(D.plus(u,-1)))
  vals,A,B,C=fval(D,u,D.one,F,F.mul(root,F.inject(D.p(j))))
  TQ=F.ratio(vals[1],F.mul(F.zeta,vals[0]))
  out.append((D.ratio(u,a),TQ))
 return out
def unitlist(f,xs):
 x=f.one
 for t in xs:
  if type(t)==tuple:u=f.p(t[1])
  elif t>0:u=f.plus(f.p(t),1)
  else:u=f.inv(f.plus(f.p(-t),1))
  x=f.mul(x,u)
 return x
def combine(D,F,ts,v):
 I=range(1,D.m+1)
 def vec(x):
  r=D.coord(x);return tuple(sum(1 if j>0 else -1 for j in r if abs(j)==i)%3 for i in I)
 B={}
 for x,Q in ts:
  z=vec(x)
  for i in range(len(z)):
   if not z[i]:continue
   if i not in B:
    if z[i]==2:z=tuple(-j%3 for j in z);Q=F.inv(Q)
    B[i]=z,Q;break
   y,R=B[i];Q=F.mul(Q,F.pw(R,-z[i]));z=tuple((a-z[i]*b)%3 for a,b in zip(z,y))
 z=vec(v);Q=F.one
 for i in range(len(z)):
  if z[i]:
   y,R=B[i];Q=F.mul(Q,F.pw(R,z[i]));z=tuple((a-z[i]*b)%3 for a,b in zip(z,y))
 assert not any(z)
 return Q
def mcheck(e,L,dlt,targets,js):
 D=Base(e,L,q=10);delta=unitlist(D,dlt)
 U=D.ratio(D.shr(D.lam,D.e//2),delta);F=Ext(D,U);dere=basisres(D,F)
 A=getts(D,F,F.root,U,js)
 B=getts(D,F,F.inv(F.root),D.inv(U),js)
 T=[unitlist(D,x) for x in targets]
 for v in T:
  Q=F.mul(combine(D,F,A,v),combine(D,F,B,v))
  x=dere(Q)
  print(D.coord(v),x,end=" ",flush=True)
  h=unitlist(D,x)
  print([D.hil(h,c) for c in T+[D.d,D.zeta]],flush=True)

def outer(D,delta,j):
 m=D.mul;c=D.const;r=D.ratio
 d0=D.shr(D.lam,D.e//2);U=r(d0,delta)
 xi=D.tm(c(-1),(D.M+1)//2)
 h=D.cb(xi);h1=D.inv(h)
 a=m(U,D.p(3*j));u=a
 for _ in range((D.q*D.e)//(3*j)):
  u=m(a,m(D.plus(u,-1),D.plus(m(h1,u),-1)))
 v=r(D.plus(u,-1),D.dif(u,h))
 # 1/W^3=Y^3 U (1-h)^2 /h
 FT=Ext(D,U)
 wt=FT.mul(FT.root,FT.inject(D.p(j)))
 vals,A,B,C=fval(D,u,D.inv(xi),FT,wt)
 TQ=FT.ratio(vals[1],FT.mul(FT.zeta,vals[0]))
 print('TQ',FT.coord(TQ),flush=True)
 h0=D.one;v0=a
 for _ in range((D.q*D.e)//(3*j)):v0=m(a,D.sq(D.plus(v0,-1)))
 vals,A,B,C=fval(D,v0,h0,FT,wt)
 TQ0=FT.ratio(vals[1],FT.mul(FT.zeta,vals[0]))
 print('TQ0',FT.coord(TQ0),'change',FT.coord(FT.ratio(TQ,TQ0)),flush=True)
 f=Ext(D,delta)
 invw=f.ratio(f.inject(D.cbrt(m(m(D.sq(D.plus(h,-1)),h1),d0))),f.root)
 invw=f.mul(invw,f.inject(D.p(j)))
 vals,A,B,C=fval(D,v,xi,f,invw,True)
 F=f.ratio(vals[1],vals[0])
 print('j',j,'t',D.coord(r(u,a)), 'e',D.coord(v),'coefs',list(map(D.v,[A,B,C])), 'F',f.coord(F),flush=True)


mcheck(18,5,[20],[[17,22],[20],[23],[25],[26],[27]],range(4,10))
mcheck(18,4,[19,23],[[19,23],[22],[26],[27]],range(5,10))
mcheck(6,1,[7,8,-9],[[7,8],[9]],range(2,4))

for e,l,cs,J in ((6,1,[7,8,-9],range(2,4)), (18,4,[19,23],range(5,10)),(18,5,[20],range(4,10))):
 D=Base(e,l,q=12);delta=unitlist(D,cs)
 for j in J:outer(D,delta,j)

