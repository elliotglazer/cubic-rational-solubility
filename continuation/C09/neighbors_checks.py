"""Explicit elliptic quotient and lattice calculations for neighbors.md."""
from itertools import product
from hashlib import sha256
from pathlib import Path
from random import Random

rng=Random(709)
models=points=quotients=0
for p in range(13,350,6):
    if any(p%k==0 for k in range(2,int(p**.5)+1)) or p==7: continue
    inv=[0]+[pow(k,-1,p) for k in range(1,p)]
    def div(x,y):
        assert y%p
        return x*inv[y%p]%p
    def eq(x,y):
        assert not (x-y)%p,(p,x,y)
    def cube(x): return x%p!=0 and pow(x,(p-1)//3,p)==1
    def same(x,y): return cube(x*y*y)
    roots={}
    sq={}
    for u in range(p):
        roots.setdefault(u**3%p,[]).append(u)
        sq.setdefault(u*u%p,[]).append(u)
    ell=sq[(-3)%p][0]
    def coeffs(a):
        D=2*a*(a*a+27)%p
        if not D or (a*a-9)*(a*a+3)%p==0:return
        om=div(3-a,3+a)
        C=div(4*om**3,1-om**3)
        theta=div(a+3*ell,a-3*ell)
        h=div(a*a-9,a*a+27)
        j=div(-6912*(9+2*C)**3,C**3*(C+4))
        eq(j,div(-27*(9-om**3)**3*(1-om**3),om**9))
        return C,D,theta,h,j
    for a in rng.sample(range(p),min(p,48)):
        original=coeffs(a)
        if not original:continue
        c,D,theta,h,j=original
        models+=1
        def add(P,Q):
            if P is None:return Q
            if Q is None:return P
            x,y=P; u,v=Q
            if x==u:
                if (y+v)%p==0:return
                s=div(3*x*x+18*x-6*c,2*y)
            else:s=div(y-v,x-u)
            X=(s*s-9-x-u)%p
            return X,(s*(x-X)-y)%p
        def mul(Q,k):
            R=None
            while k>0:
                if k%2:R=add(R,Q)
                Q=add(Q,Q); k//=2
            return R
        curve=[(x,y) for x in range(p) for y in sq.get((x**3+(c-3*x)**2)%p,[])]
        P=(0,c)
        assert mul(P,3) is None
        points+=len(curve)
        for x,y in curve:
            if not x:continue
            U=(x-div(12*c,x)+div(4*c*c,x*x))%p
            V=y*(1+div(12*c,x*x)-div(8*c*c,x**3))%p
            eq(V**2,U**3+9*U**2+54*c*U+432*c-27*c*c)
            u=div(-U-12,3); v=div(V,ell**3)
            eq(v*v,u**3+(-c-4-3*u)**2)
            if mul((x,y),3) is None: eq(U,-12)
        if (len(curve)+1)%7 or len(curve)+1<=28:continue
        Q=next(R for R in curve if mul(R,7) is None)
        ker=[mul(Q,k) for k in range(1,7)]
        def image(R):
            if R is None or R in ker:return
            x,y=R
            for K in ker:
                x1,y1=add(R,K)
                x+=x1-K[0]; y+=y1-K[1]
            return x%p,y%p
        images={image(R) for R in curve}
        x,y=image(P)
        u,v=next((Z for Z in images if Z and Z[0]!=x),(None,None))
        if u is None:continue
        A=div(y*y-v*v-x**3+u**3-9*x*x+9*u*u,x-u)
        B=(y*y-x**3-9*x*x-A*x)%p
        for R in images:
            if R:
                i,k=R; eq(k*k,i**3+9*i*i+A*i+B)
        slope=div(3*x*x+18*x+A,2*y)
        eq(slope*slope,3*x+9)
        if not slope:continue
        cp=y*div(-3,slope)**3%p
        assert same(cp,c) and same(cp+4,c+4)
        if (cp+2)*(2*cp+9)%p==0:continue
        good=False
        for om in roots[div(cp,cp+4)]:
            for sign in (1,-1):
                b=sign*div(3*(1-om),1+om)%p
                _,Dp,thetap,hp,_=coeffs(b)
                assert same(Dp,D)
                if same(thetap,theta) and same(hp,h):good=True
        assert good,(p,a,c,cp)
        quotients+=1
print("models",models,"point checks",points,"degree-seven quotients",quotients)
assert quotients>60

# Isogeny comparison at off-diagonal second and t,t third digits.
count=0
for k,m,theta,d,L in product((1,-1),range(3),range(3),range(3),range(3)):
    l=-k*m; thp=k*theta+m*d; Lp=L-k*m*theta+m*m*d
    assert not (-theta+l*d+k*thp)%3
    assert not (-k*theta-m*d+thp)%3
    assert not (L-l*theta-Lp+m*thp)%3
    count+=1
print("motion coefficients",count)
for name in ("neighbors.md","neighbors.tex","neighbors_checks.py"):
    print(sha256(Path(name).read_bytes()).hexdigest(),name)
assert not any(t in Path("neighbors.log").read_text() for t in ["Overfull","Warning","Undefined"])
print("PASS")
