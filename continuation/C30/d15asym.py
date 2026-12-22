from fractions import Fraction as F
def m(x,n=3):
 x=F(x)
 return x.numerator*pow(x.denominator,-1,n)%n
def e(x):
 if not x:return 2000
 x=F(x)
 def v(n):
  a=0
  while n%3==0:n//=3;a+=1
  return a
 return v(x.numerator)-v(x.denominator)
def det(M):
 if not M:return F(1)
 return sum((-1)**i*a*det([r[:i]+r[i+1:] for r in M[1:]]) for i,a in enumerate(M[0]))
def model(s):
 global t,w,H,Q,D,J,R,A,B,L,W
 t=1/(3*F(s))
 w=t*(t+1);H=t**3;Q=(t+1)**3;D=3*w+2;J=D/Q;R=H*J;A=J+2-1/H;B=J+H
 L=(w-1)*(2*w+1)**2/(H*(Q+1)**2)
 W=(A*A-4*R-L*(B*B-4*R))/R
def eq(u,v,x,q=0):
 def g(c,y):return y**3-3*R*x*x*y+R*c*x**3+3*q*(y*y-c*x*y+R*x*x)
 return g(A,u)-L*g(B,v)+W*q**3
def hess(u,v,x,q):
 # H / 3
 a=2*(u+q);b=-2*L*(v+q);c=-2*R*x-A*q;d=L*(2*R*x+B*q);i=2*u-A*x;j=-L*(2*v-B*x)
 r=2*R*((A-L*B)*x-u+L*v+(1-L)*q)
 k=-A*u+L*B*v+2*R*(1-L)*x
 return [[a,0,c,i],[0,b,d,j],[c,d,r,k],[i,j,k,2*W*q]]
def sq(z):
 return (e(z),m(z/F(3)**e(z)))
def test(s,ip=0,jp=1,kp=None):
 model(s)
 x=F(ip)/t;v=jp*t
 if kp is None:kp=next(a for a in range(3) if not m(eq(1,v,x,3*a),9))
 q=F(3*kp)
 u=1
 for j in range(1,8):
  u=next(i for i in range(u,3**(j+1),3**j) if not m(eq(i,v,x,q),3**(j+2)))
 return sq(det(hess(u,v,x,q)))
if __name__=='__main__':
 for s in range(1,27):
  if s%3==0:continue
  print(s,*[test(s,i) for i in range(3)])
