"""Small finite checks for C23/c4.md and C20/positive-c4.md. No external packages."""
from itertools import product
from random import Random

def boundary(p):
    # A nonsplit residual secant at each suitable point on D_{00}.
    ns = 0
    for b in range(p):
        if pow((9+16*b*b)%p,(p-1)//2,p)!=p-1:
            continue
        assert b and (1+2*b*b)%p
        for t in (0,1,2,3,7):
            x,y,z,u=t,1,-2*t,b+t
            assert (x*y*(x+y)-z*u*(z+u))%p == t*(1+2*b*b+t-2*t*t)%p
        ns += 1
    assert ns >= (p-3)//2
    return ns

def norm(t,p):
    x,y=t
    return (-x*y*(x+y))%p
def f(t,p):
    return (norm(t[:2],p)-norm(t[2:],p))%p
def polar(t,s,p):
    x,y,z,u=t
    a,b,c,d=s
    return (-a*y*(2*x+y)-b*x*(2*y+x)+c*u*(2*z+u)+d*z*(2*u+z))%p
def sec(a,b,p):
    u,v=polar(b,a,p),polar(a,b,p)
    return tuple((u*x-v*y)%p for x,y in zip(a,b))
def normcheck(p,rng):
    d={}
    for a in product(range(p),repeat=2):
        d.setdefault(norm(a,p),[]).append(a)
    def point():
        k=rng.choice(list(d))
        return rng.choice(d[k])+rng.choice(d[k])
    count=0
    for _ in range(300):
        a,b=point(),point()
        c=sec(a,b,p)
        if polar(a,b,p)*polar(b,a,p)==0:
            continue
        assert f(c,p)==0 and any(c)
        g=sec(a,c,p)
        assert any(g) and all((x*Y-y*X)%p==0 for x,y in zip(g,b) for X,Y in zip(g,b))
        count+=1
    return count
def plus(*x):return tuple(sum(v)%3 for v in zip(*x))
def smul(c,x):return tuple(c*a%3 for a in x)
def rot(x):return (-x[1]%3,x[0])
def rotate(x,n):
    for _ in range(n%4):x=rot(x)
    return x
def times(g,h):
    m,x,z=g
    n,y,t=h
    u=rotate(y,m)
    return (m+n)%4,plus(x,u),(z+t+x[0]*u[1]-x[1]*u[0])%3
def center():
    count=0
    group=list(product(range(4),list(product(range(3),repeat=2)),range(3)))
    for g in group:
        m,x,z=g
        if not m%2:continue
        h=times(g,g)
        q=times(h,h)
        assert q[:2]==(0,(0,0))
        assert all(times(g1,q)==times(q,g1) for g1 in group)
        assert (q[2]==0)==any(times(g,u)==times(u,(m,(0,0),0)) for u in group)
        count+=1
    return count
def rankcheck():
    # In the quotient by Pi + ker(F), only u, w, Jw enter the argument.
    v=list(product(range(3),repeat=2))
    def rk(x,y):
        if (x[0]*y[1]-x[1]*y[0])%3:return 2
        return int(any(x+y))
    count=0
    for u,w,jw,t in product(v,v,v,range(3)):
        if rk(w,u)==int(any(u)): continue
        assert sum(rk(plus(w,smul(t,u)),plus(jw,smul(a,u)))>int(any(u)) for a in range(3))>=2
        count+=1
    return count
if __name__=='__main__':
    rng=Random(31573)
    print('Nonsplit residual secants',sum(boundary(p) for p in (101,107,113,131,137,149)))
    print('Third intersection identities',sum(normcheck(p,rng) for p in (13,17,19,23,29,31,37,41,43)))
    print('Order-four central tests',center())
    print('F9 rank increment tests',rankcheck())
