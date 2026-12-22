"""Independent finite linear test for one-source transfer rigidity.
Columns of a 5x5 matrix F and the target coboundary parameter b
are the 26 unknowns. Only congruence modulo Z is tested for marks.
"""
from itertools import product
field=range(3)
def rot(v):
 return [[1,0,0,0,0]]+[[-v[i]]+[int(i==j) for j in field]+[0] for i in field]+[[-sum(a*a for a in v)]+[-a for a in v]+[1]]
def compose(A,B):
 return [[sum(x*y for x,y in zip(row,col))%3 for col in zip(*B)] for row in A]
def trans(p):
 return [[int(i==p[j]) for j in range(5)] for i in range(5)]
def gauss(rows,n):
 rows=[[x%3 for x in row] for row in rows]
 rank=0
 leading=[]
 for c in range(n):
  j=next((i for i in range(rank,len(rows)) if rows[i][c]),None)
  if j is None:continue
  leading.append(c)
  rows[j],rows[rank]=rows[rank],rows[j]
  rows[rank]=[v*rows[rank][c]%3 for v in rows[rank]]
  for i in range(len(rows)):
   if i==rank:continue
   q=rows[i][c]
   if q:rows[i]=[(x-q*y)%3 for x,y in zip(rows[i],rows[rank])]
  rank+=1
 return rows,leading
def solve(rows):
 R,L=gauss(rows,26)
 if any(row[-1] for row in R[len(L):]):return
 J=[i for i in range(26) if i not in L]
 assert len(J)<=6
 for x in product(field,repeat=len(J)):
  v=[0]*26
  for i,z in zip(J,x):v[i]=z
  for i,row in zip(L,R):
   v[i]=(row[-1]-sum(a*b for a,b in zip(row,v)))%3
  yield v
p=trans([0,2,3,1,4]);g=compose(rot((1,0,0)),p)
u=(1,1,1);a=(1,-1,0)
U=rot(u);A=rot(a)
ell_U=(0,-1,1,0,0);ell_A=(0,-1,-1,0,0)
ell_p=(-1,0,0,0,0)
# Rotational correction for g=r_e1 p on eta(p)=−h mod z cancels eta(r_e1).
for mode in ('A','H3','B3'):
 surjections=survivors=solutions=0
 for x,y,k,l in product(field,repeat=4):
  if (x*l-y*k)%3==0:continue
  surjections+=1
  V=[x*i+y*j for i,j in zip(u,a)]
  W=[k*i+l*j for i,j in zip(u,a)]
  if mode=='A':triples=[(U,ell_U,V),(A,ell_A,W)]
  else:triples=[(A,ell_A,V),(p if mode=='H3' else g,ell_p,W)]
  rows=[]
  for mat,mark,v in triples:
   target=rot(v)
   for i,j in product(range(5),repeat=2):
    row=[0]*27
    for t in range(5):
     row[5*i+t]+=mat[t][j]
     row[5*t+j]-=target[i][t]
    rows.append(row)
   for i in range(4):
    row=[0]*27
    for t in range(5):row[5*i+t]=mark[t]
    row[25]=0 if not i else -v[i-1]
    row[26]=[0,-v[0],v[1],0][i]
    rows.append(row)
  for i in range(4):
   row=[0]*27;row[5*i+4]=1;rows.append(row)
  success=False
  for F in solve(rows):
   M=[F[5*i:5*i+5] for i in range(5)]
   assert len(gauss(M,5)[1])==5 and mode=='A'
   success=True;solutions+=1
  survivors+=int(success)
 print(mode,surjections,"surjections,",survivors,"admissible,",solutions,"maps, 0 singular.")
 assert survivors==(12 if mode=='A' else 0)
