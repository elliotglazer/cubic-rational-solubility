"""Check the matching-primary identities polynomially by monomial exponents.
No arithmetic decision or global duality is tested."""
from itertools import product
triples=list(product(range(3),repeat=3))
def s(e):return sum(e)%3
def wt(e):return (e[1]-e[2])%3
def trans(g,h):
    w,b,f,e=g
    k,l,F,E=h
    return ((w+k)%3,(b+l)%3,tuple((F[i]+f[(i+k)%3])%3 for i in range(3)),tuple((E[i]+e[(i+l)%3])%3 for i in range(3)))
def B(g):return g[1]*wt(g[2])
def cup(g,h):
    w,b,f,e=g
    k,l,F,E=h
    return -b*wt(F)+b*k*s(f)+wt(e)*k
def C(g,h):
    w,b,f,e=g
    k,l,F,E=h
    return wt(f)*l+wt(e)*k-s(f)*l*k
n=0
for w,b,k,l in product(range(3),repeat=4):
 for f in triples:
  for e in triples:
   if s(f)!=s(e):continue
   g=(w,b,f,e)
   assert (f[1]-f[2]+s(f)-wt(f)-s(f))%3==0
   coeff=(f[0],f[1],f[2]-s(f))
   assert (coeff[0]-coeff[2]+wt(f)+s(f))%3==0
   for F in triples:
    h=(k,l,F,F)
    assert (cup(g,h)-B(g)-B(h)+B(trans(g,h))-C(g,h))%3==0
    n+=1
# Exponents in the independent Laurent basis x0,x1,u0,u1,a.
def add(*args):return tuple(map(sum,zip(*args)))
def sc(n,v):return tuple(n*z for z in v)
def sub(v,u):return add(v,sc(-1,u))
x0,x1,u0,u1,a=[tuple(int(i==j) for i in range(5)) for j in range(5)]
x=[x0,x1,sub(a,add(x0,x1))]
u=[u0,u1,sub(a,add(u0,u1))]
z=sc(0,a)
G=list(product(range(3),repeat=2))
def act(g,v):
    i,j=g
    return add(*(sc(e,h) for e,h in zip(v,[x[i],x[(i+1)%3],u[j],u[(j+1)%3],a])))
def plus(g,h):return tuple((r+s)%3 for r,s in zip(g,h))
def fac(g,h):
    w,b=g
    k,l=h
    W,B=plus(g,h)
    M=b*w+l*k-B*W+([0,1,-1][w])*l+([0,1,-1][b])*k
    assert M%3==0
    return add(sc(M//3,a),sc(-l,[z,x[2],sc(-1,x[1])][w]),sc(-k,[z,u[2],sc(-1,u[1])][b]),sc((b+l)//3,sub(x[2],x[1])),sc((w+k)//3,sub(u[2],u[1])))
for g,h,k in product(G,repeat=3):
    assert add(act(g,fac(h,k)),fac(g,plus(h,k)))==add(fac(g,h),fac(plus(g,h),k))
sig,tau=(1,0),(0,1)
assert fac(plus(sig,sig),sig)==sub(u[2],u[1])
assert fac(plus(tau,tau),tau)==sub(x[2],x[1])
assert sub(fac(tau,sig),fac(sig,tau))==sub(x[2],u[2])
print(n,'radical exponent and pair comparisons, 729 crossed-product cocycle identities, and three defining relations passed.')
