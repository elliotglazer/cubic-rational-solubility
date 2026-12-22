import mixed as M
from mixed import I,RREF,null,plus,times,mul,unit,mono,val,deriv,add
def init(P):
 global p
 p=M.p=P
init(1000003)
def eq(m,c):
 s=m-3;j=2*m+3;k=m+3
 h=-(s*j*j+27*c)*I(m**3)%p
 L=I(h)
 A={(3,0,0,0):9,(1,1,1,0):-27*c*s,(1,0,2,0):27*c*m*s,(1,0,0,2):27*c*L,
 (0,3,0,0):c*s*s,(0,1,0,2):-3*c*s*j*L,(0,1,1,1):-6*c*m*m*s,(0,1,2,0):3*c*m*s*s*j,
 (0,0,0,3):-c*m*k*L,(0,0,1,2):3*c*s*k*j*L,(0,0,2,1):3*c*m*m*s*k,(0,0,3,0):c*s*s*(-m*j*k-27*c)}
 return plus(A)
def jets(m,c):
 def diff(n):
  from math import comb
  return [(-1)**(i+1)*comb(n,i)*I(i)%p for i in range(1,n+1)]
 def EQ(x,y):
  return times(((x-3)*(2*x+3)**2+27*y)%p,eq(x,y))
 f=eq(m,c)
 fm=plus(*[times(u,plus(EQ(m+i,c),times(-1,EQ(m,c)))) for i,u in enumerate(diff(10),1)])
 fc=plus(*[times(u,plus(EQ(m,c+i),times(-1,EQ(m,c)))) for i,u in enumerate(diff(4),1)])
 return f,fm,fc
def pts(m,c):
 f,fm,fr=jets(m,c)
 J=[mul(deriv(f,i),{a:1}) for i in range(4) for a in mono(2)]
 K=mono(4)
 soc,=null([[h.get(a,0) for a in K] for h in J])
 sig=dict(zip(K,soc))
 u,v=[[sum(b*sig[add(a,unit(i))] for a,b in h.items())%p for i in range(4)] for h in (fm,fr)]
 assert u[:2]==[0,0] and v[:2]==[0,0]
 return [[u[2],v[2]],[u[3],v[3]]]
def inv2(A):
 (a,b),(c,d)=A;e=I(a*d-b*c)
 return [[d*e%p,-b*e%p],[-c*e%p,a*e%p]]
def mm(A,B):
 return [[sum(x*y for x,y in zip(ai,bj))%p for bj in zip(*B)] for ai in A]
def exc(m,c):
 j=2*m+3;s=m-3
 O=-s*(m+1)*I(j)%p;Op=(-(2*m-2)-2*O)*I(j)%p
 M=-3*m*I(j)%p;C=O*I(c)%p
 T=mm(mm(pts(M,C),[[-9*I(j*j)%p,0],[Op*I(c)%p,-C*I(c)%p]]),inv2(pts(m,c)))
 Q=I(T[0][0])
 T=[[v*Q%p for v in h] for h in T]
 return M,C,T
def LC(x,y,u):
 return [(a+b*u)%p for a,b in zip(x,y)]
def diff(F,i,j):return deriv(deriv(F,i),j)
def dot(w,x):return sum(a*b for a,b in zip(w,x))%p
def vec(y,v):return [0,0,y,v]
def J(F,Z):return [val(deriv(F,i),Z) for i in range(4)]
def H(F,Z):return [[val(diff(F,i,j),Z) for j in range(4)] for i in range(4)]
def ext(m,c):
 M,C,T=exc(m,c)
 f,g=eq(m,c),eq(M,C)
 W=[vec(1,0),vec(0,1),vec(1,1),vec(2,1)]
 Z=[vec(*[dot(h,w[2:]) for h in T]) for w in W]
 S=val(g,Z[0])*I(val(f,W[0]))%p
 assert all((val(g,z)-S*val(f,w))%p==0 for z,w in zip(Z,W))
 A=[J(g,z)+[S*x%p for x in J(f,w)[:2]] for z,w in zip(Z,W)]
 R,pivs=RREF(A)
 K,=null([v[:4] for v in A])
 B=[]
 for n in range(2):
  t0=[0]*4
  for i,j in enumerate(pivs):
   t0[j]=R[i][4+n]
  ma=[]
  for z,w in zip(Z[:2],W[:2]):
   h=H(g,z)
   ma.append([dot(K,[dot(R,K) for R in h]),2*dot(K,[dot(R,t0) for R in h]),S*H(f,w)[n][n]-dot(t0,[dot(R,t0) for R in h])])
  u=RREF(ma)[0][1][2]
  assert RREF(ma)[0][0][2]==u*u%p, (ma,K,RREF(ma))
  B.append(LC(t0,K,u))
 B.extend(Z[:2])
 assert all((val(g,[dot(col,w) for col in zip(*B)])-S*val(f,w))%p==0 for w in mono(3))
 return S,B
def sm(x):
 from math import isqrt
 a,b,c,d=p,0,x,1
 while abs(c)>isqrt(p//2):
  t=a//c;a,b,c,d=c,d,a-c*t,b-d*t
 return str(c*d//abs(d))+('/'+str(abs(d)) if abs(d)!=1 else '')
if __name__=='__main__':
 for m,c in [(2,6),(2,4),(2,5),(4,2),(5,2),(6,2)]:
  s,b=ext(m,c)
  print(m,c,sm(s),[[sm(v) for v in row] for row in b])
