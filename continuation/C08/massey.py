from itertools import combinations
V=['m','x','c','w','g','u']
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
m,x,c,w,g,u=B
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
D=[('jac',a@(b^d)+b@(d^a)+d@(a^b)) for a,b,d in combinations(B,3)]
for a,b,k in [(m,x,'N'),(m-w,x-c+g,'z1'),(m+w,x-c-g,'z2'),(c+g,m+w-g,'H'),(c-g,m-w+g,'H2')]:
 D.extend([(k+str(j),r@(a^b)) for j,r in enumerate([a,b])])
T=c@(c^g)
solve(T,D)
D.extend([('W',w@(w^x)),('X',x@(w^x))])
solve(T,D)
D.extend([(k,r@(w^x)) for k,r in zip(V,B)])
solve(T,D)
D.extend([(k+'p',r@((c^w)+(u^g))) for k,r in zip(V,B)])
solve(T,D)
D.extend([(f'{i}{j}{k}',a@(b^d)) for i,a in enumerate(B) for j,b in enumerate(B) for k,d in enumerate(B) if (i>=3)+(j>=3)+(k>=3)>=2])
solve(T,D)
D.extend([(k+'base',r@(m^x)) for k,r in zip(V,B)])
solve(T,D)
for excluded in [['cp'],['cp','c'],['cp','c','X','x'],['cp','c','X','x','m']]:
 print('exclude',excluded)
 solve(T,[(r,t) for r,t in D if r not in excluded])
