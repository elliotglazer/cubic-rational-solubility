from itertools import product,combinations
for s,y,z,d in product([1,-1],range(-1,2),range(-1,2),range(-1,2)):
 v=[(1+y,0,s),(1+z-d,s+d-y,y-d),(1+z+d,-s-d-y,-d-y),(1+z-y,-y,-s-d)]
 v=[tuple(a%3 for a in x) for x in v]
 def vals(M,A,P):return [(m*M+a*A+p*P)%3 for m,a,p in v]
 def goodp(M,eps):
  h=vals(M,1,eps)
  if len(set(h))==1:return True
  if eps==1:h[1],h[2]=h[2],h[1]
  if h[0] or h[2]:
   return sum(x!=0 for x in h)==1
  # cluster at 1 and 3. difference class −alpha
  return h[1]==h[3] or 2 in [h[1],h[3]]
 def good3(M):
  h=vals(M,0,1)
  if h[0]:return len(set(h[1:]))==1
  return True
 p1=[m for m in [1,-1] if goodp(m,1)]
 p2=[m for m in [1,-1] if goodp(m,-1)]
 p3=[m for m in [1,-1] if good3(m)]
 if p1 and p2 and p3:print(s,y,z,d,v,p1,p2,p3)
