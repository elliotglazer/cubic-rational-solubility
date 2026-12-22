"""Section and incidence checks on the C30 contact plane."""
from collections import Counter,defaultdict
from itertools import product,permutations
def plus(*P):return [sum(v)%p for v in zip(*P)]
def times(s,P):return [s*v%p for v in P]
def dot(P,Q):return sum(x*y for x,y in zip(P,Q))%p
def line(P,Q):
    return [(P[i-2]*Q[i-1]-Q[i-2]*P[i-1])%p for i in range(3)]
def polynomial(*forms):
    z={(0,0,0):1}
    for L in forms:
        x=defaultdict(int)
        for I,c in z.items():
            for j,b in enumerate(L):
                J=list(I);J[j]+=1
                x[tuple(J)]+=b*c
        z=x
    return z
def reduce_forms(*forms):
    x=polynomial(*forms)
    for i in (4,3):
        for j in range(5-i):
            k=4-i-j;c=x[(i,j,k)]
            x[(i-3,j+3,k)]-=c*lam
            x[(i-3,j,k+3)]-=c*lpr
            x[(i-2,j+1,k+1)]+=12*c*h
    return [x[(i,j,4-i-j)]%p for i in range(3) for j in range(5-i)]
def kernel(A,B,C):
    rows=list(zip(A,B,C))
    for R,S in zip(rows,rows[1:]):
        v=line(R,S)
        if any(v):
            if all(not dot(v,t) for t in rows):return v
            return None
    return None
def run(Z):
    roots=[];Dpts=[]
    for i in range(3):
        J=Z*zeta**i%p
        Y=h*(s+1)*J%p
        T=(Y+div(R,Y))%p
        assert not (T**3-3*R*T-R*A)%p
        roots.append(T)
        P=[(2+2*s)%p,div(J,2*h),div(s,J)]
        z,m,n=P
        assert not(z**3-12*h*z*m*n+lam*m**3+lpr*n**3)%p
        Dpts.append(P)
    if len(set(roots))<3:return
    chords=[line(Dpts[i-2],Dpts[i-1]) for i in range(3)]
    tangents=[[(z*z-4*h*m*n)%p,(lam*m*m-4*h*z*n)%p,(lpr*n*n-4*h*z*m)%p] for z,m,n in Dpts]
    tests=[]
    for T in roots:
        ell=[qq*(div(T*T,R)-1)%p,div(f*(alpha+T),alpha-beta),div(-g*(beta+T),alpha-beta)]
        tests.append([reduce_forms(ell,tangents[i],chords[i-2],chords[i-1]) for i in range(3)])
    hit=tuple(sig for sig in permutations(range(3)) if kernel(*[tests[i][sig[i]] for i in range(3)]))
    assert hit==((0,1,2),)
    K=kernel(*[tests[i][i] for i in range(3)])
    zz=div(s*Z*Z,2*h)
    Xs=[zz*pow(zeta,-i,p)%p for i in range(3)]
    assert not any(line(K,[(x+div(s**3,x))%p for x in Xs]))
    cnt[hit]+=1
cnt=Counter()
for p in [97,103,181,223,307,601,1009,2011]:
    div=lambda a,b:a*pow(b,-1,p)%p
    cubes={v**3%p:v for v in range(1,p)}
    zeta=next(v for v in range(2,p) if pow(v,3,p)==1)
    for s in range(2,p):
        H=div((2*s-1)*(2-s),8*s)
        D=(9-8*H)%p
        Z=cubes.get((2*s-1)%p);h=cubes.get(H)
        if not (Z and h):continue
        R=H*D%p;A=(8*H**2-7*H+1)*D%p
        f=div(s*s+2*s+4,s);g=div(4*s*s+2*s+1,s)
        lam=div(2*(8-s**3),s*(s-1));lpr=div(2*(1-8*s**3),s*(s-1))
        if not all(v%p for v in (f,g,lam,lpr,R,A*A-4*R,1-H,1-8*H,3-8*H)):continue
        alpha=div(-(2-s)*(s+1)*g,2*s*f)
        beta=div(-(2*s-1)*(s+1)*f,2*s*g)
        ds=div(alpha*f**3,(alpha-beta)*lam)
        assert ds==div(-beta*g**3,(alpha-beta)*lpr)
        qq=div(-4*h*ds,f*g)
        run(Z)
print(cnt)
