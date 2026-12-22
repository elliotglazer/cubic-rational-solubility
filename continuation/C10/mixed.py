import itertools
from fractions import Fraction
def mono(n):
 return [m for m in itertools.product(range(n+1),repeat=4) if sum(m)==n]
def add(a,b):return tuple(x+y for x,y in zip(a,b))
def sub(a,b):return tuple(x-y for x,y in zip(a,b))
def unit(i):return tuple(int(i==j) for j in range(4))
def plus(*h):
 g={}
 for f in h:
  for a,b in f.items():g[a]=g.get(a,0)+b
 return {a:b%p for a,b in g.items() if b%p}
def times(v,f):return {a:b*v%p for a,b in f.items() if b*v%p}
def mul(g,h):
 f={}
 for a,v in g.items():
  for b,u in h.items():
   d=add(a,b);f[d]=(f.get(d,0)+u*v)%p
 return f
def deriv(g,i):
 return {sub(a,unit(i)):b*a[i]%p for a,b in g.items() if a[i]}
def I(x):return pow(x,-1,p)
def RREF(mat):
 m=list(map(list,mat))
 r=0;c=len(m[0]);pivs=[]
 for j in range(c):
  i=next((i for i in range(r,len(m)) if m[i][j]%p),None)
  if i is None:continue
  m[r],m[i]=m[i],m[r]
  pivs.append(j)
  u=I(m[r][j]);m[r]=[x*u%p for x in m[r]]
  for i in range(len(m)):
   if i!=r and m[i][j]%p:
    u=m[i][j];m[i]=[(x-u*y)%p for x,y in zip(m[i],m[r])]
  r+=1
 return m,pivs
def null(mat):
 m,pivs=RREF(mat)
 out=[]
 for j in range(len(m[0])):
  if j in pivs:continue
  v=[0]*len(m[0]);v[j]=1
  for i,k in enumerate(pivs):v[k]=-m[i][j]%p
  out.append(v)
 return out
def eq(m,r):
 c=(m+1-m**3*(r+1)**2*I(27*r))%p
 s=m-3;j=2*m+3;k=m+3
 l=I(r)
 A={(3,0,0,0):9,(1,1,1,0):-27*c*s,(1,0,2,0):27*c*m*s,(1,0,0,2):27*c*l,
 (0,3,0,0):c*s*s,(0,1,0,2):-3*c*s*j*l,(0,1,1,1):-6*c*m*m*s*(r-1)*l,(0,1,2,0):3*c*m*s*s*j,
 (0,0,0,3):-c*m*k*(r-1)*l*l,(0,0,1,2):3*c*s*k*j*l,(0,0,2,1):3*c*m*m*s*k*(r-1)*l,(0,0,3,0):c*s*s*(-m*j*k-27*c)}
 return plus(A)
def par(t,d):
 m=-3*d*(t-1)*I(d*d+d*(t-1)+(t-1)**2)%p
 r=(2-t)*(t*t-t+1)*I(t**3)%p
 dm=-3*(I(d)-(t-1)*t*t*I(d**4))*(1-((t-1)*I(d))**2)*I((1+(t-1)*I(d)+(t-1)**2*I(d*d))**2)%p
 dr=((2-t)*(2*t-1)-(t*t-t+1)-3*(2-t)*(t*t-t+1)*I(t))*I(t**3)%p
 return m,r,dm,dr
def jets(m,r):
 # F has degree <=9 in m, after multiplication by r^3 degree <=6 in r.
 def diff(n):
  from math import comb
  return [(-1)**(i+1)*comb(n,i)*I(i)%p for i in range(1,n+1)]
 f=eq(m,r)
 fm=plus(*[times(u,plus(eq(m+i,r),times(-1,f))) for i,u in enumerate(diff(9),1)])
 fr=plus(*[times(u,plus(times(((r+i)*I(r))**3,eq(m,r+i)),times(-1,f))) for i,u in enumerate(diff(6),1)],times(-3*I(r),f))
 return f,fm,fr
def val(f,v):
 return sum(c*pow(v[0],a[0],p)*pow(v[1],a[1],p)*pow(v[2],a[2],p)*pow(v[3],a[3],p) for a,c in f.items())%p
def pts(t,d):
 m,r,dm,dr=par(t,d)
 f,fm,fr=jets(m,r)
 J=[mul(deriv(f,i),{a:1}) for i in range(4) for a in mono(2)]
 M=mono(4)
 soc,=null([[h.get(a,0) for a in M] for h in J])
 sig=dict(zip(M,soc))
 u,v=[[sum(b*sig[add(a,unit(i))] for a,b in h.items())%p for i in range(4)] for h in (fm,fr)]
 w=[(x*dm+y*dr)%p for x,y in zip(u,v)]
 g=[deriv(f,i) for i in range(4)]
 return (m,r),(u,v,w), [val(f,h) for h in (u,v,w)],[[val(gi,h) for gi in g] for h in (u,v,w)]
if __name__=='__main__':
 p=709
 print(pts(195,32))
 for t in range(3,24):
  for d in range(1,p):
   if (d**3-t**3-1)%p==0:
    try: print(t,d,pts(t,d)[:3]);break
    except: continue
