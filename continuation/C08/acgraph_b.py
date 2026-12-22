"""Graph of the local branch above the AC neutral split sextic.
Adapt the finite extensions from C27 and base arithmetic via mw6."""
from mw6 import neutral,digit
ns=neutral.profile(6,[1,0,1,0,0,0])
F,t,j=[ns['ns'][k] for k in ('F','a','pi')]
j=-j
zeta=(-1+j)*F(2).inv()
beta=(1+3*j)*(1-3*j).inv()
from extensions import over, fix, isc
from itertools import product

one=F(1)
def ratio(x,y):
 a=x.val(); b=y.val()
 assert a<100 and b<100 and (a-b)%3==0,(a,b)
 return x.div(a)*y.div(b).inv()
def pt(C,Z):
 X=C*Z**3
 for _ in range(6):X=X-(X*(1-X)-C*Z**3)*(1-2*X).inv()
 assert (X*(1-X)-C*Z**3).val()>60
 return X,Z
def fR(T,X,Z):
 return ratio(1+T(zeta**2*X)-Z*j,T(X))
def depth(x,p,n=27):
 return fix(x,n,p)[1]
def cubert(x):
 y,n=fix(x,9,t)
 assert n>9
 for _ in range(8):y=y+(y**3-x).div(6)*(1+t**2)*(y**2).inv()
 assert (x-y**3).val()>70
 return y
def check(e=1,r=0):
 W=zeta**e*beta**r
 b=-W**2
 R=((-1+t**2)**3-1)*(b-1).inv()
 C=(1+t**5)*(1+t**7)*(1+t**8)**2*beta**r
 y,n=fix(C,9,t)
 C=C*y.inv()**3
 assert n==5 and (C-1).val()==5
 D,rho,alpha=over(F,t,C,6)
 print('C',e,r,digit(C),flush=True)
 out=[]
 Zs=[t**2,t**2+t**3]
 gen=[pt(C,z) for z in [t,t**2,t**3]]
 corr=[D(1-X) for X,Z in gen]
 for z in Zs:
  A=pt(C,z)
  xp,zp=A
  Y=1-xp
  for i,k,l in product((0,1,-1),repeat=3):
   xm,zm=pt(C.inv(),z+i*t**2+k*t**3+l*t**4)
   if isc(1-xm,Y,9,t):break
  else: raise AssertionError()
  M,s,Q=over(F,t,Y,6)
  qm_=Q*cubert((1-xm)*Y.inv())
  # Q³=1-xp, qm³=1-xm
  base=fR(D,xp,alpha*zp)*fR(D,xm,alpha.inv()*zm)
  for ex in product((0,1,2),repeat=3):
   tmp=D(1)
   for k,h in zip(ex,corr):tmp=tmp*h**k
   if isc(base,tmp,27,rho):break
  else:raise AssertionError('middle D')
  aux=one
  for k,(X,Z) in zip(ex,gen):aux=aux*(1-X)**k
  for k in range(3):
   qm=qm_*zeta**k
   if isc((Q-zeta)*(qm-zeta),(Q*zeta-1)*(qm*zeta-1)*aux,27,s):break
  else:raise AssertionError('middle M')
  N,h,g=over(M,s,M(C),18)
  assert (g**3-M(C)).val()>260 and (alpha**3-C).val()>110
  assert (Q**3-Y).val()>110 and (qm**3-(1-xm)).val()>110
  def fQ(x,z):return ratio((N(x)-z)*j,N(x*(x-1)))
  H=fQ(Q,g*zp)*fQ(qm,g.inv()*zm)**2
  for n,(X,Z) in zip(ex,gen):H=H*fR(N,X,g*Z)**((-n)%3)
  # Decode the first entry by echelon reduction over N.
  V=[N(t).div(9)]+[N(1+t**n) for n in (1,2,4,7,8,9)]
  piv=ns['span'](V,h,81)
  Yd=depth(Y,t,9)
  expected={7:[28,37,46,64,80,81],8:[26,35,44,62,77,81]}
  print("piv",sorted(piv))
  res=depth(H,h,81)
  assert res>0
  coord=ns['row'](piv,H,[0]*len(V),h,81)
  assert not coord[1],coord
  if len(out)==0:Y8=Y
  if len(out)==1:assert depth(Y*Y8.inv(),t,9)==9
  print('y',Yd,'Zm',digit(zm,5),'corr',ex,k,'res',res,'negative coordinates',coord[2],flush=True)
  out.append(coord[2][:4])
 d=[(v-u)%3 for u,v in zip(*out)]
 V=[(1+t**n) for n in (1,2,4)]
 L=ns['span'](V,t,4)
 q=ns['row'](L,(1+t**2)**(-2),[0]*3,t,4)
 print('diff',d,'U',q,flush=True)
if __name__=='__main__':
 for r in (0,1,2):check(1,r)
