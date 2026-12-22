"""Finite sieve in fano-signed-quartics.md. Python 3, standard library.

The only field used is F_59. Polynomials use ascending coefficient lists.
The reduced degree-four Jacobian representatives are Mumford pairs (a,b)
for effective divisors cut out by a(z)=0, w=b(z) on w^2=F(z).
The empty tuple is the zero polynomial. All arithmetic is integral.
"""

from itertools import product


def pool():
    out = []
    for v in product(range(9), range(-8, 9), range(-6, 7), range(-4, 5)):
        if next((x for x in v if x), 0) <= 0:
            continue
        a,b,c,d = v
        height6 = (13*a*a+22*b*b+28*c*c+34*d*d-8*a*b+4*a*c
                   +16*a*d+32*b*c+20*b*d+8*c*d)
        if height6 > 444:
            continue
        # Shift by the signed-row sum relation, keeping torsion zero.
        length = min(abs(a+i+j)+2*abs(b+i+j)
                     +abs(c-i)+abs(c-j)+abs(d-i)+abs(d-j)+abs(j)+abs(i)
                     for i,j in product(range(-5,6),repeat=2) if (i-j)%3==0)
        if length > 4:
            out.append(v)
    return out


p=59
def tr(A):
    while A and A[-1]%p==0:A.pop()
    return A
def mul(A,B):
    C=[0]*(len(A)+len(B)-1)
    for i,a in enumerate(A):
        if a:
            for j,b in enumerate(B): C[i+j]+=a*b
    return tr([a%p for a in C])
def add(A,B):
    C=A.copy()+[0]*max(len(B)-len(A),0)
    for i,b in enumerate(B):C[i]=(C[i]+b)%p
    return tr(C)
def scale(A,t):return tr([(a*t)%p for a in A])
def sub(A,B):return add(A,scale(B,-1))
def divm(A,B):
    u=pow(B[-1],-1,p)
    A=A.copy()
    C=[0]*(len(A)+1-len(B))
    while len(A)>=len(B):
        k=len(A)-len(B)
        t=A[-1]*u%p;C[k]=t
        for i,b in enumerate(B):A[k+i]=(A[k+i]-b*t)%p
        tr(A)
    return tr(C),A
def gcd(A,B):
    s,t=[1],[];u,v=[],[1]
    while B:
        q,r=divm(A,B)
        A,B=B,r
        s,u=u,sub(s,mul(q,u))
        t,v=v,sub(t,mul(q,v))
    k=pow(A[-1],-1,p)
    return scale(A,k),scale(s,k),scale(t,k)
def div(A,B):
    q,r=divm(A,B)
    assert not r
    return q
def red(A,B):
    # Hyperelliptic reduction.
    B=divm(B,A)[1]
    while len(A)>5:
        A=div(sub(F,mul(B,B)),A)
        A=scale(A,pow(A[-1],-1,p))
        B=divm(scale(B,-1),A)[1]
    assert not divm(sub(F,mul(B,B)),A)[1]
    return (tuple(A),tuple(B))
O=((1,),())
def plus(P,Q):
    # Cantor addition in odd degree.
    if P==O:return Q
    if Q==O:return P
    a,b=map(list,P);c,d=map(list,Q)
    V=add(b,d)
    g,u,v=gcd(a,c)
    x=add(mul(mul(u,a),d),mul(mul(v,c),b))
    if g!=[1]:
        g,w,t=gcd(g,V)
        x=div(add(mul(w,x),mul(t,add(F,mul(b,d)))),g)
    return red(mul(div(a,g),div(c,g)),x)
def neg(P):return P[0],tuple((-v)%p for v in P[1])
def mm(P,m):
    if m<0:return mm(neg(P),-m)
    R=O
    while m:
        if m%2:R=plus(R,P)
        m//=2
        if m:P=plus(P,P)
    return R
def point(x,y):
    assert (sum(k*pow(x,i,p) for i,k in enumerate(F))-y*y)%p==0
    return red([-x%p,1],[y%p])
def inv(i):return pow(i,-1,p)
def generate(u):
    # Specialize the four generators at a smooth parameter.
    global F
    d=1+3*u*u;b=2-3*u*u
    F=[0]*10;F[0]=(-d**6*inv(3))%p;F[3]=-18*b*d**3*u%p;F[6]=-243*u*u*b*b%p;F[9]=972*u**3%p
    z=d*inv(3*u)%p
    w=2*d**3*(1-9*u*u)*inv(9*u**3)%p
    a=point(z,w)
    v=red([z*z%p,z,1],[w])
    def pair(j):
        # conjugate pair of z=(u+1/lam)*zeta^j, w=(1+lam*u)^3*(1+3lam*u-9u^2)/lam
        # z0=u-lam/3 ; z1=(1-u)/2+lam*(3u+1)/6
        c,e=(u,-inv(3)) if not j else ((1-u)*inv(2),(3*u+1)*inv(6))
        a=1-9*u*u;b=(3*u-3*u**3)
        # (a+b*lam)*(a+3u*lam)/lam
        m=a*(3*u+b);n=9*b*u*inv(3)-a*a*inv(3)
        if e%p:
            return red([(c*c+3*e*e)%p,-2*c%p,1],[(m-n*c*inv(e))%p,(n*inv(e))%p])
        if n%p:return O
        return mm(point(c,m),2)
    return (a,v,pair(0),pair(1))
def interpol(xvals,yvals):
    # return rational function a/b via Newton interpolation
    A=[];g=[1]
    def evalp(B,x):
        t=0
        for a in reversed(B):t=(t*x+a)%p
        return t
    for x,y in zip(xvals,yvals):
        d=(y-evalp(A,x))*inv(evalp(g,x))%p
        A=add(A,scale(g,d))
        g=mul(g,[-x%p,1])
    return g,A
def rec(xvals,yvals,H,L):
    # Rational reconstruction modulo the vanishing polynomial V.
    V,P=interpol(xvals,yvals)
    T,B=[],[1]
    while len(P)>H+1:
        q,r=divm(V,P);V,P=P,r
        B,T=sub(T,mul(q,B)),B
        if len(B)>L+1:return None
    d=gcd(P,B)[0]
    P,B=div(P,d),div(B,d)
    a=inv(B[-1])
    return scale(P,a),scale(B,a)
def nrm(A):
    return scale(A,inv(A[-1])) if A else []
def degodd(A):
    # Extract factors whose multiplicities are prime to p, including
    # those greater than p, then recurse on the remaining p-th power.
    if len(A)<=1:return 0
    g=gcd(A,tr([(i*a)%p for i,a in enumerate(A)][1:]))[0]
    H=div(A,g)
    d=0;sign=1
    while len(H)>1:
        d+=sign*(len(H)-1)
        sign=-sign
        A=div(A,H)
        H=gcd(A,H)[0]
    assert all(not c or i%p==0 for i,c in enumerate(A))
    return d+degodd(A[::p])
def disc(a,b,c,d,e):
    ac=mul(a,c);bd=mul(b,d);ce=mul(c,e);ae=mul(a,e)
    i=add(add(scale(ae,12),scale(bd,-3)),mul(c,c))
    j=add(add(scale(mul(ae,c),72),scale(mul(bd,c),9)),add(scale(add(mul(a,mul(d,d)),mul(e,mul(b,b))),-27),scale(mul(c,mul(c,c)),-2)))
    return sub(scale(mul(i,mul(i,i)),4),mul(j,j))
def lcm(A,B):return nrm(mul(div(A,gcd(A,B)[0]),B))

def sieve(C):
    samples={v:[] for v in C}
    for u in range(1,46):
        assert pow(-3*u*u,3,p)!=1
        M=generate(u)
        if O in M:continue
        G=[{n:mm(V,n) for n in range(-8,9)} for V in M]
        H={};J={}
        for v in C:
            a,b,c,d=v
            if (a,b) not in H:H[a,b]=plus(G[0][a],G[1][b])
            if (c,d) not in J:J[c,d]=plus(G[2][c],G[3][d])
            T=plus(H[a,b],J[c,d])
            if len(T[0])==5:samples[v].append((u,T[0][:-1]))
    short=[v for v in C if len(samples[v])<33]
    print("Fewer than 33 degree-four samples",short)
    remaining=[]
    for v in C:
        S=samples[v]
        if len(S)<33:continue
        coeffs=[rec([u for u,a in S],[a[j] for u,a in S],16,16) for j in range(4)]
        if None in coeffs:continue
        # Assemble one primitive tuple of projective coefficients.
        h=[1]
        for a,b in coeffs:h=lcm(h,b)
        A=[mul(a,div(h,b)) for a,b in coeffs]+[h]
        if max(map(len,A))>17:continue
        # The discriminant's odd part has degree at most eight.
        d=disc(*A)
        if not d or degodd(d)<=8: remaining.append(v)
    print("Remaining combinations",remaining)
    return set(short+remaining)


if __name__=="__main__":
    C=pool()
    print("Candidates",len(C))
    assert len(C)==1775
    L=sieve(C)
    assert L=={(1,2,0,0),(2,3,0,0),(3,2,0,0),(4,3,0,0),
                                                (2,2,0,0),(3,3,0,0),(4,4,0,0)}
