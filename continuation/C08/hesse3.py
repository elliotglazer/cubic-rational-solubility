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
D=[('jac',a@(b^d)+b@(d^a)+d@(a^b)) for a,b,d in combinations(B,3)]
x=X+Y+d;c=X+Y-d;m=s-d
T=c@(c^g)
D.extend([(f'{i}{j}{k}',a@(b^l)) for i,a in enumerate(B) for j,b in enumerate(B) for k,l in enumerate(B) if (i>=4)+(j>=4)+(k>=4)>=2])
for a,b,k in [(m,x,'N'),(m-w,x-c+g,'z1'),(m+w,x-c-g,'z2'),(c+g,m+w-g,'H'),(c-g,m-w+g,'H2'),(X,g-w,'X'),(Y,g-w,'Y'),(d,g+w,'D'),(s,g,'S')]+[(a-b,a-l,f'{V[i]}{V[j]}{V[k]}') for i,j,k in combinations(range(4),3) for a,b,l in [(B[i],B[j],B[k])]]:
 D.extend([(k+str(j),r@(a^b)) for j,r in enumerate([a,b])])
solve(T,D)
for a in (w,g):
 D.extend([('generic',a@(b^d)) for b,d in combinations(B[:4],2)])
 solve(T,D)
for i,b in enumerate(B[:4]):
 for j,d in enumerate(B[:4]):
  if i==j:continue
  D.append((f'{V[i]}{V[j]}w',b@(d^w)))
solve(T,D)
for i,b in enumerate(B[:4]):
 D.append((f'{V[i]}{V[i]}w',b@(b^w)))
solve(T,D)
for i,b in enumerate(B[:4]):
 for j,d in enumerate(B[:4]):
  if i==j:continue
  D.append((f'{V[i]}{V[j]}g',b@(d^g)))
solve(T,D)
