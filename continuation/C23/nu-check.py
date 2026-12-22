"""Verify the two-sign control formulas in C23/nu.md over F3."""
from itertools import product
from random import Random

# tuple (nu, r=(a,b), center, mu, L vector, d vector, VJ, VS, P)
zero=(0,0)
def times(c,v):return tuple((c*x)%3 for x in v)
def add(*vv):return tuple(sum(x)%3 for x in zip(*vv))
def dot(v,w):return sum(x*y for x,y in zip(v,w))%3
def J(v):return (v[1],-v[0]%3)
def S(v):return tuple(dot(x,v) for x in Srows)
def eta(r,z):
    x,y=r
    return add(times(-z,r),(-x*x*y,x*y*y)),(-z)%3,J(r)
def R(g,w):
    n,r,z=g[:3]
    d,m,p=w
    p=times(n,p)
    return add(times(n,d),times(m+dot(r,p),r),times(z,J(p))),(m-dot(r,p))%3,p
def bil(x,y):return (dot(x[0],y[2])+x[1]*y[1]+dot(x[2],y[0]))%3
def mul(g,h):
    n,r,z,m,L,d,VJ,VS,P=g
    n1,t,z1,m1,K,e,WJ,WS,Q=h
    u=times(n,t)
    b=dot(t,S(t))
    v=(VJ+WJ+m*z1-dot(L,J(u)))%3
    w=(VS+WS-m*b-dot(L,S(u)))%3
    f=R(g,(e,b,S(t)))[0]
    p=(P+Q-bil((d,dot(r,S(r)),S(r)),R(g,eta(t,z1))))%3
    return n*n1%3,add(r,u),(z+z1+dot(r,J(u)))%3,(m+m1)%3,add(L,times(n,K),times(-m,u)),add(d,f),v,w,p
def elt(n=1,r=zero,z=0,m=0,L=zero,d=zero,VJ=0,VS=0,P=0):return (n,r,z,m,L,d,VJ,VS,P)
def powr(g,a):
    out=elt()
    while a:
        if a%2:out=mul(out,g)
        g=mul(g,g);a//=2
    return out
def inv(g):
    y=powr(g,53)
    assert mul(g,y)==elt()
    return y
def comm(g,h):return mul(mul(g,h),mul(inv(g),inv(h)))
rng=Random(39151)
def rand():return rng.randrange(3)
def ranv():return rand(),rand()
def rang():return elt(rng.choice((1,2)),ranv(),rand(),rand(),ranv(),ranv(),rand(),rand(),rand())
count=0
for i,j,k in product(range(3),range(3),(1,2)):
    Srows=((i,j),(j,k))
    a,b,h=elt(r=(1,0)),elt(r=(0,1)),elt(m=1)
    z=comm(a,b)
    u,v,w=comm(z,h),comm(b,comm(b,h)),comm(b,comm(b,z))
    assert u[6] and u[7]==0 and v[7] and v[6]==0
    assert w[8] and w[:8]==elt()[:8]
    for _ in range(120):
        f,g,r=rang(),rang(),rang()
        assert mul(mul(f,g),r)==mul(f,mul(g,r))
        s=mul(f,g)
        d0,m0,p0=eta(f[1],f[2]);d1,m1,p1=R(f,eta(g[1],g[2]))
        assert (add(d0,d1),(m0+m1)%3,add(p0,p1))==eta(s[1],s[2])
        t=elt(2,L=ranv(),d=ranv(),VJ=rand(),VS=rand(),P=rand())
        t2=mul(t,t)
        assert t2[:6]==elt()[:6]
        assert t2==mul(mul(g,t2),inv(g))
        for x in (u,v,w):
            assert mul(mul(t,x),mul(t,x))==mul(t2,mul(x,x))
        count+=1
print('Signed multiplication, conjugacy and control tests',count)
for l,a,b in product(range(3),repeat=3):
    assert ((1+l)*a-b)%3 or (b-l*a)%3 or (a==b==0)
    assert ((1+l)*a-l*b)%3 or (b-a)%3 or (a==b==0)
print('Both retention systems nonsingular for every correction')
