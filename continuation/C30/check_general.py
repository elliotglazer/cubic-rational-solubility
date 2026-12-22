from itertools import product
from collections import Counter
hits=Counter()
for p in [13,19,31,37,43,61,67,73,79]:
 def div(x,y):return x*pow(y,-1,p)%p
 def vand(v):return (v[0]-v[1])*(v[1]-v[2])*(v[2]-v[0])%p
 def det(a,b,c):return sum(a[i]*(b[i-2]*c[i-1]-b[i-1]*c[i-2]) for i in range(3))%p
 def neg(x):return x[0],x[2],x[1]
 z=next(i for i in range(2,p) if (i**2+i+1)%p==0)
 lam=(z-z*z)%p
 for m in range(1,p):
  A=0
  roots=[[] for i in range(p)]
  for t0 in range(p):
   roots[(-t0**3-A*t0)%p].append(t0)
  for B in range(p):
   C=(B-m)%p
   U=div(-4*A**3-27*B*C,27*m)
   t,r,u=roots[B],roots[C],roots[U]
   if not all(len(v)==3 for v in (t,r,u)):continue
   sign=div(vand(u)*3*lam*m,vand(t)*vand(r))
   assert sign in [1,p-1]
   for i in range(3):
    good=set(range(6))
    for s in range(min(10,p)):
     a=div(s**3+A*s+B,m)
     if a in [0,1]:continue
     def pt(v,m):return tuple(div(3*(m-k)*(s-k),3*k*k+A) for k in v)
     P=pt(t,u[i])
     v,w=pt(r,-u[i-2]),pt(r,-u[i-1])
     x=div(P[0]+z*z*P[1]+z*P[2],3)
     y=div(P[0]+z*P[1]+z*z*P[2],3)
     F=[(1-a)%p,pow(x,3,p),pow(y,3,p)]
     for n in range(3):
      Q=F[-n:]+F[:-n]
      if det(v,neg(w),neg(Q)):good.discard(2*n)
      if det(v,neg(w),Q):good.discard(2*n+1)
    hits[1 if sign==1 else -1,tuple(sorted(good))]+=1
assert all(k[1]==((0,) if k[0]==1 else (1,)) for k in hits)
print(hits)
print(sum(hits.values()),"pure cubic line comparisons")
count=0
for p in [7,13,19,31,37,43,61,67,73,79]:
 def div(x,y):return x*pow(y,-1,p)%p
 z=next(i for i in range(2,p) if (i**2+i+1)%p==0)
 for U,V in product(range(1,p),repeat=2):
    if (U**3-V**3)%p==0:continue
    B,C=-U**3,-V**3
    f=div(U*V,V-U)
    x=[div(z*z*U-z**i*V,z*U-z**i*V) for i in range(3)]
    L3=div(x[1],x[2])
    assert L3==div(V**3-U**3,(V-U)**3)
    assert div(f**3,L3)==div(B*C,B-C)
    for b,e in enumerate([1,x[2],div(1,x[1])]):
       assert div(div(U*z**b*V,z**b*V-U),f)==e
    count+=1
print(count,"pure cubic rotation comparisons")
