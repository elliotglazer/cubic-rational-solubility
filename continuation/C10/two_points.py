from itertools import product,combinations_with_replacement
def ADD(*L):return tuple(sum(v)%3 for v in zip(*L))
def scale(t,L):return tuple(t*x%3 for x in L)
zero=(0,)*4
E=[tuple(int(i==j) for j in range(4)) for i in range(4)]+[(1,)*4]
def avg(x,y):return scale(2,ADD(x,y))
def pairs(L):return {avg(x,y) for x,y in combinations_with_replacement(L,2)}
def pset(m,e):
 a,b,c,h,o=E
 if e==-1:b,c=c,b
 S=[scale(m,r) for r in (a,b,o)]+[scale(-m,ADD(c,h)),ADD(scale(m+1,c),scale(-1,h)),ADD(scale(m+1,h),scale(-1,c))]
 return set(S)
def evals(s,y,z,d,M,A,P):
 v=[(1+y,0,s),(1+z-d,s+d-y,y-d),(1+z+d,-s-d-y,-d-y),(1+z-y,-y,-s-d)]
 return tuple((m*M+a*A+p*P)%3 for m,a,p in v)
def match(wild=None):
 for t in product([1,-1],range(-1,2),range(-1,2),range(-1,2)):
  mask=evals(*t,1,0,0)
  if mask not in pairs(E):continue
  data=[[m for m in [1,-1] if evals(*t,m,1,e) in pairs(pset(m,e))] for e in [1,-1]]
  if not all(data):continue
  if wild:
   data.append([(m,evals(*t,m,0,1)) for m in [1,-1] if evals(*t,m,0,1) in wild(m)])
   if not data[-1]: continue
  print(t,mask,data)
if __name__=='__main__':match()
