from itertools import product,combinations
def add(*x):return tuple(sum(y)%3 for y in zip(*x))
def neg(x):return tuple(-a%3 for a in x)
def pair(i,j):
 i,j=sorted([i,j]);return {(1,3):(0,1,2),(2,3):(0,1,1)}.get((i,j),(0,0,0))
for s,y,z,d in product([1,-1],range(-1,2),range(-1,2),range(-1,2)):
 v=[(1+y,0,s),(1+z-d,s+d-y,y-d),(1+z+d,-s-d-y,-d-y),(1+z-y,-y,-s-d)]
 v=[add(x) for x in v]
 inds=[i for i in range(4) if v[i][0]%3]
 if len(inds)>1:continue
 j=inds[0]
 print('abce'[j],s,v)
 for k in [2,3]:
  for J in combinations(range(4),k):
   if j not in J:continue
   g=add(*[v[i] for i in J],*[pair(q,r) for q,r in combinations(J,2)])
   i,h=J[:2]
   if k==2:k0=add(v[i],neg(pair(i,h)))
   else:
    l=J[-1]
    k0=add(v[i],neg(v[h]),pair(l,h),neg(pair(l,i)))
   k0=add(k0,*([neg(g)]*k0[0]))
   print(' ',''.join('abce'[i] for i in J),g,k0)
