"""Tests for split sharing. theta^6=-3, theta^2=-pi, j=theta^3."""
import sys
sys.path.insert(0,'../C06')
import neutral
ns=neutral.profile(6,[1,0,0,0,0,0])
F,t,j,zeta,beta,valcode,row,span=[ns['ns'][k] for k in ('F','a','pi','zeta','beta','valcode','row','span')]
pi=-t*t
inv2=F(2).inv()
def digit(x,n=20):
 s=''
 for i in range(n):
  r=(x.res()+1)%3-1
  s+='.+-'[r];x=(x-r).div()
 return s
def norm(x):return x.div(3*(x.val()//3))
def Q3():
 x0=-F(1);y0=t*(1+t*t*inv2)
 assert (y0*y0-x0**3-pi*pi*x0*x0-pi*x0-inv2**2).val()>100
 m=(3-2*pi**2+pi).div()*(2*y0.div()).inv()
 x2=m*m-pi*pi-2*x0
 y2=m*(x0-x2)-y0
 l=(y2-y0).div()*(x2-x0).div(2).inv()
 U=l*l-t*t*(pi**2+x0+x2)
 V=l*(t*t*x0-U)-t**3*y0
 assert (V*V-U**3-pi**2*U*U*t**2-pi*U*t**4-inv2**2*t**6).val()>90
 return U,V
def shift(x,y,u,v,tau=t):
 l=(v-tau**3*y)*(u-tau**2*x).inv()
 x1=(l*l-u).div(2*tau.val())-pi*pi-x
 y1=(x-x1).div(tau.val())*l-y
 assert (y1*y1-x1**3-pi**2*x1*x1-pi*x1-inv2**2).val()>50
 return x1,y1
def labels(s=1,r=0):
 D=zeta**s*beta**r
 l=-(D+D**2*(beta**(-3*r))).inv()
 assert (l-1).val()>=12
 lam=F(1)
 for _ in range(7):lam=lam+(lam**3-l).div(6)*(lam**2).inv()
 assert (lam**3-l).val()>70
 a0=(D-D**2*beta**(-3*r)).div(3)*(-3)*inv2*l
 x=(lam**2-1).div(2)*(-1)
 y=a0.div(6)*(-1)
 assert (y*y-x**3-pi**2*x*x-pi*x-inv2**2).val()>70
 U,V=Q3()
 return [a0,3*shift(x,y,U,V)[1],3*shift(x,y,U,-V)[1]]
if __name__=='__main__':
 for s in (1,-1):
  for r in range(3):
   ys=labels(s,r)
   print(s,r,digit(ys[0]),[(a-ys[0]).val() for a in ys[1:]], [digit(a-ys[0],25)[10:] for a in ys[1:]])
