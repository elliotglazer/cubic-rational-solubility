"""Exact tests for the three degree-one t-graphs with a Kummer chain contact."""
from math import gcd
from itertools import combinations
from nine_w import strip
zero=(0,0,0)
one=(1,0,0)
T=(0,1,0)  # T^3=9
def add(a,b):return tuple(x+y for x,y in zip(a,b))
def scale(a,k):return tuple(k*x for x in a)
def sub(a,b):return add(a,scale(b,-1))
def mul(x,y):
 a,b,c=x;d,e,f=y
 return a*d+9*(b*f+c*e),a*e+b*d+9*c*f,a*f+b*e+c*d
def adj(x):
 a,b,c=x
 return a*a-9*b*c,9*c*c-a*b,b*b-a*c
def norm(x):return abs(mul(x,adj(x))[0])
def div(x,y):
 m=mul(y,adj(y))[0];n=mul(x,adj(y))
 assert m and all(a%m==0 for a in n)
 return tuple(a//m for a in n)
def det(M):
 M=list(map(list,M));n=len(M)
 prev=one
 for i in range(n-1):
  if M[i][i]==zero:
   j=next((a for a in range(i+1,n) if M[a][i]!=zero),None)
   if j==None:return zero
   M[i],M[j]=M[j],M[i]
  for k in range(i+1,n):
   for j in range(i+1,n):
    M[k][j]=div(sub(mul(M[i][i],M[k][j]),mul(M[i][j],M[k][i])),prev)
  prev=M[i][i]
 return M[-1][-1]
def prod(a,b):
 c=[zero]*(len(a)+len(b)-1)
 for i,x in enumerate(a):
  for j,y in enumerate(b):c[i+j]=add(c[i+j],mul(x,y))
 return c
def addP(a,b):
 n=max(len(a),len(b))
 return [add(x,y) for x,y in zip(a+[zero]*(n-len(a)),b+[zero]*(n-len(b)))]
def cube(a):return prod(prod(a,a),a)
def lin(f,q):
 g=[zero]*(len(f)-1);v=zero
 for i in range(len(f)-1,-1,-1):
  v=add(f[i],scale(v,q))
  if i:g[i-1]=v
 assert v==zero
 return g
def formula(P,Q,roots):
 G=cube(P);U=cube(Q)
 h=addP(G,prod([(-3,0,0),zero,(-6,0,0)],U))
 F=prod(P,addP(prod(G,prod(h,h)),prod([(4,0,0)],prod(cube([(-1,0,0),zero,one]),cube(U)))))
 for x in roots:F=lin(F,x)
 return F
def bezout(f):
 n=len(f)-1
 b=[[zero]*n for _ in range(n)]
 for i,x in enumerate(f):
  for j,y in enumerate(f):
   if not j:continue
   u=scale(mul(x,y),j)
   for k in range(j-1,i):
    b[k][i+j-2-k]=add(b[k][i+j-2-k],u)
   for k in range(i,j-1):
    b[k][i+j-2-k]=sub(b[k][i+j-2-k],u)
 return b
def test(f):
 n=len(f)-1;r=(n+2)//2+1
 b=bezout(f);g=0
 for I in combinations(range(n),r):
  for J in combinations(range(n),r):
   g=strip(gcd(g,norm(det([[b[i][j] for j in J] for i in I]))))
   if g==1:break
  if g==1:break
 print('degree',n,'minor',r,'norm gcd',g)
 return g
if __name__=='__main__':
 two=scale(one,2)
 cases=[([T,T],[two],[-1]*4+[1]*2),([T,T],[T,sub(two,T)],[-1]*4+[1]*2+[0]*2)]
 assert [test(formula(P,Q,roots)) for P,Q,roots in cases]==[127**3,1]
 assert pow(3,42,127)==107
