"""Split geometric identities. Here σ is a formal simultaneous reindexing."""
from itertools import product
n=nroot=0
for p in [13,19,31,37,43,61,67,73,79]:
 def div(x,y):return x*pow(y,-1,p)%p
 def prod3(v):return v[0]*v[1]*v[2]%p
 def four(v):return div(v[0]+z*z*v[1]+z*v[2],3)
 z=next(i for i in range(2,p) if (i**2+i+1)%p==0)
 for A in range(1,p):
  roots=[[] for i in range(p)]
  for t0 in range(p):roots[(-t0**3-A*t0)%p].append(t0)
  for B in range(p):
   C=(B-A)%p
   U=div(-4*A**3-27*B*C,27*A)
   t,r,u=roots[B],roots[C],roots[U]
   if not all(len(v)==3 for v in (t,r,u)):continue
   for u in (u,u[::-1]):
    w=div(four(u),four(t))
    assert (w**3-1)%p
    assert div(prod3([u[0]-x for x in t]),prod3([u[i]-t[i] for i in range(3)]))==div(w**3-1,(w-1)**3)
    assert prod3([u[0]-x for x in t])==div(4*A**3+27*B*B,27*A)
    c=[div(u[1]-t[-j],u[0]-t[1-j]) for j in range(3)]
    assert prod3(c)==1
    for j in range(3):
     assert c[j]==div(z*(w-z**((-1-j)%3)),w-z**((1-j)%3))
     assert div(c[(j+1)%3],c[j])==div((w-z**((1-j)%3))**3,w**3-1)
     nroot+=1
     for s in range(12):
      if s in t or s in r:continue
      def coords(i,l):
       k=t[(i-j+l)%3]
       return div(3*(u[l]-k)*(s-k),3*k*k+A)
      a=[coords(1,l) for l in range(3)]
      b=[coords(2,l) for l in range(3)]
      m=[div(y,x) for x,y in zip(a,b)]
      assert pow(c[j],3,p)==prod3(m)
      assert (b[0]-b[1]-c[j]*(a[0]-a[1]))%p==0
      assert (div(1,a[2]*c[j])+div(1,b[0])+div(c[j],m[0]*b[1]))%p==0
      assert (div(1,a[2]*c[j])+div(c[j],m[1]*b[0])+div(1,b[1]))%p==0
      n+=1
print(nroot,"translation and Fourier identities,",n,"collinearity identities passed.")
