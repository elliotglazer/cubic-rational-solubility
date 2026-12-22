from itertools import product
def cubic_solutions(p):
 z=next(i for i in range(2,p) if (1+i+i*i)%p==0)
 def kv(x):
  v=pow(x,(p-1)//3,p)
  if v==0: return -1
  return next(i for i in range(3) if pow(z,i,p)==v)
 div=lambda x,y:x*pow(y,-1,p)%p
 for m in range(1,p):
  if m**3%p==1:continue
  for a in range(1,p):
   d=a+m**3+1
   N=a*a-a*(m**3+1)+m**6-m**3+1
   D=d**3-27*a*m**3
   if D%p==0 or (D-4*d*N)%p:continue
   if kv(div(a,D))!=0:continue
   H=div(m-z,m-z*z)
   Th=div(d+3*m*(z*z*m+z),d+3*m*(z*m+z*z))
   u=div(a+z*z*m**3+z,a+z*m**3+z*z)
   L=div(u-z,u-z*z) if (u-z*z)%p else 0
   B=kv(L)-kv(L)+kv(div(1+z,1+z*z))-kv(z) if L else -1
   Z=div(m+z,m+z*z) if (m+z*z)%p else 0
   rows=[H,Th,u,L,z,Z,m,d,a,m-1,m+1,div(1+u,1-u)]
   if all(v%p for v in rows):yield [kv(v) for v in rows]
def report(rows):
 rows=list(rows)
 cols=list(zip(*rows))
 print(len(rows),'rows')
 R={}
 for i,c in enumerate(cols):
  v=list(c)+[int(j==i) for j in range(len(cols))]
  for j in range(len(rows)):
   if not v[j]:continue
   if j not in R:
    R[j]=[x*v[j]%3 for x in v];break
   v=[(x-y*v[j])%3 for x,y in zip(v,R[j])]
  else: print('relation',v[len(rows):])
report(v for p in (7,13,19,31,37,43,61,67,73,79,109) for v in cubic_solutions(p))
