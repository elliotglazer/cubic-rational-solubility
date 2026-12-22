from itertools import combinations
V=['X','Y','D','S','w','g']
n=len(V);L=list(combinations(range(n),2))
class A(tuple):
 def __new__(cls,q):return tuple.__new__(cls,[x%3 for x in q])
 def __add__(a,b):return A(x+y for x,y in zip(a,b))
 def __neg__(a):return A(-x for x in a)
 def __sub__(a,b):return a+(-b)
 def __mul__(a,b):return A(x*b for x in a)
 __rmul__=__mul__
 def __xor__(a,b):return A(a[i]*b[j]-a[j]*b[i] for i,j in L)
 def __matmul__(a,b):return A(x*y for x in a for y in b)
B=[A(int(i==j) for j in range(n)) for i in range(n)]
X,Y,d,s,w,g=B
def solve(q,D):
 t={}
 for j,(d,v) in enumerate(D+[('?',q)]):
  h=A(int(i==j) for i in range(len(D)+1))
  while any(v):
   i=next(i for i,y in enumerate(v) if y)
   if i not in t:
    t[i]=(v*v[i],h*v[i]);break
   a,b=t[i];h=h-v[i]*b;v=v-v[i]*a
  if j==len(D):
   if any(v):
    print('unresolved',[(f'{V[i//len(L)]}.{V[L[i%len(L)][0]]}{V[L[i%len(L)][1]]}',x) for i,x in enumerate(v) if x])
    return False
   print('solved',[(D[i][0],-v if v==1 else 1) for i,v in enumerate(h[:-1]) if v]);return True
D=[];x=X+Y+d;c=X+Y-d;m=s-d
T=c@(c^g)
D.extend([(f'{i}{j}{k}',a@(b^l)) for i,a in enumerate(B) for j,b in enumerate(B) for k,l in enumerate(B) if (i>=4)+(j>=4)+(k>=4)>=2])
def anti(v):
 return A(0 if (i//len(L)>=4)+sum(j>=4 for j in L[i%len(L)])!=1 else u for i,u in enumerate(v))
s0=-g+w; z=0*w; P=[X,Y,d,s,g-w,s0]
def det(i,j):
 if j<i:i,j=j,i
 if i in (2,3) and j in (4,5):return w*(-1)**(i+j)
 return z
for a,b,k in [(m,x,'N'),(m-w,x-c+g,'z1'),(m+w,x-c-g,'z2'),(c+g,m+w-g,'H'),(c-g,m-w+g,'H2')]+[(P[i]-P[k]+det(j,k)-det(i,j),P[j]-P[k]+det(i,k)-det(i,j),f'{i}{j}{k}.') for i,j,k in combinations(range(6),3)]:
 D.extend([(k+str(j),anti(r@(a^b))) for j,r in enumerate([a,b])])
solve(T,D)
for a in (w,g):
 D.extend([('generic',a@(b^d)) for b,d in combinations(B[:4],2)])
 solve(T,D)
for i,b in enumerate(B[:4]):
 for j,d in enumerate(B[:4]):
  if i==j:continue
  D.append((f'{V[i]}{V[j]}w',b@(d^w)))
solve(T,D)
D0=[(r,t) for r,t in D if r!='generic' and len(r)!=3 or r.startswith("jac")]
extra=[(f'{V[i]}{V[i]}w',b@(b^w)) for i,b in enumerate(B[:4])]
solve(T,D0+extra)
solve(T,D0+extra+[('generic',a@(b^d)) for a in (w,g) for b,d in combinations(B[:4],2)])
solve(T,D0+[(f'{V[i]}{V[j]}w',b@(d^w)) for i,b in enumerate(B[:4]) for j,d in enumerate(B[:4])])
solve(T,D0+[(str((i,j)),b@(d^w)) for i,b in enumerate(B[:4]) for j,d in enumerate(B[:4])]+[('anti',w@(b^d)) for b,d in combinations(B[:4],2)])
