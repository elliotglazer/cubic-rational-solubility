from pathlib import Path
import sys
sys.dont_write_bytecode=True
sys.path.insert(0,str(Path('../C27').resolve()))
from deep import F,a,pi,zeta,fix,over,isc
C=(1+a**10)*(1+a**14)**2
D,rho,Z=over(F,a,C,10)
assert (Z**3-C).val()>100
def point(k,sgn,b=F(1)):
 x=(a**k)*b
 tau=C**sgn
 h=F(-1)
 for _ in range(7):h=h-(h*(h+1)+tau*x**3)*(2*h+1).inv()
 return h,Z**sgn*x
def fR(H,z):
 assert (z**3+H*(1+H)).val()>81
 x=(zeta**2-zeta)*H+(1-zeta)-3*zeta*z
 y=(zeta**2-1)*(-1-H)
 return x,D(y)
def valcode(x,prime=rho,ep=45):
 x=x.div(3*(x.val()//3))
 if x.val():return (0,x.val()%3)
 y,n=fix(x,ep,prime)
 if n>ep:return ep+1,0
 return n,(x*y.inv()**3-1).div(n).res()
def quotient(x,y):
 n,m=x.val(),y.val()
 return x.div(n)*y.div(m).inv()*rho**((n-m)%3)
def ob(P):
 v=[fR(*z) for z in P]
 return quotient(v[0][0]*v[1][0],v[0][1]*v[1][1])
if __name__=='__main__':
 for k in (1,2,3,4,5):
  P=[point(k,s) for s in [1,-1]]
  H,H1=[p[0] for p in P]
  print(k,valcode(H,a,15),valcode(H1,a,15),isc(H,H1,15,a))
  if isc(H,H1,15,a):
   v=ob(P);print('obstr',valcode(v))
def reduce(z,Dct):
 n,k=valcode(z)
 while k and n in Dct:
  x,t=Dct[n]
  z=z*x**((-k*t)%3)
  n,k=valcode(z)
 if k:Dct[n]=z,k
 return n,k
if __name__=='__main__':
 piv={}
 for n in range(1,16):
  if n%3==0 and n!=15:continue
  print('base',n,reduce(D(1+a**n),piv.copy()))
 for k in (3,4,5):
  p=point(k,1)[0]
  print('l',k,reduce(D(p),piv))
 for k in (3,5):
  print('v',k,reduce(ob([point(k,s) for s in [1,-1]]),piv.copy()))
