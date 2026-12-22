"""Small deterministic checks of the formulas in pencil.tex and exploratory notes.
The tests are calculations over finite fields. They do not test global
existence assertions or the additional conjecture on simultaneous primes.
"""
from itertools import product

def inv(x):
    assert x%q
    return pow(x, q-2, q)

def vector(x):
    return (x%q, 0, 0) if isinstance(x, int) else x

def plus(x, y):
    return tuple((a+b)%q for a,b in zip(vector(x),vector(y)))

def neg(x):
    return tuple((-a)%q for a in vector(x))

def sub(x,y):
    return plus(x,neg(y))

def mul(x,y):
    x0,x1,x2 = vector(x)
    y0,y1,y2 = vector(y)
    return ((x0*y0+c*(x1*y2+x2*y1))%q,
            (x0*y1+x1*y0+c*x2*y2)%q,
            (x1*y1+x2*y0+x0*y2)%q)

def power(x,n):
    a=vector(1)
    while n>0:
        if n%2:
            a=mul(a,x)
        x=mul(x,x)
        n=n//2
    return a

def div(x,y):
    assert vector(y)!=vector(0)
    return mul(x,power(y,q**3-2))

def scale_cubics(q,T,k,degree,j):
    # R = j * rho^degree, rho^3=c for the irreducible X^3-c
    A = -3*k % q
    T2 = k*inv(T)%q
    R = mul(j,power((0,1,0),degree))
    R2 = div(k,R)
    T3,T23=T**3%q,T2**3%q
    R3,R23=power(R,3)[0],power(R2,3)[0]
    B,C=-(T3+T23)%q,-(R3+R23)%q
    if B==C or T3==T23 or R3==R23:
        return None
    t=[(pow(z,i,q)*T+pow(z,(-i)%3,q)*T2)%q for i in range(3)]
    r=[plus(mul(pow(z,i,q),R),mul(pow(z,(-i)%3,q),R2)) for i in range(3)]
    assert all((v**3+A*v+B)%q==0 for v in t)
    assert all(plus(power(v,3),plus(mul(v,A),C))==vector(0) for v in r)
    D=(B-C)%q
    x=[div(sub(t[1],v),sub(t[2],v)) for v in r]
    assert mul(x[0],mul(x[1],x[2]))==vector(1)
    L3=div(x[1],x[2])
    f=mul(-T2,div(sub(T,R),sub(R,T2)))
    for b in (0,1,2):
        Rb=mul(R,z**b)
        fb=mul(-T2,div(sub(T,Rb),sub(Rb,T2)))
        assert div(fb,f)==(vector(1),x[2],div(1,x[1]))[b]
    expr=(4*A**3+27*B*C)
    J=(expr-27*(T3-T23)*(R3-R23))*inv(54*D)%q
    J2=(expr+27*(T3-T23)*(R3-R23))*inv(54*D)%q
    assert div(power(f,3),L3)==vector(J)
    assert J*J2%q==k**3%q
    BJ=-expr*inv(27*D)%q
    assert (BJ+J+J2)%q==0
    assert (BJ-(B+(-4*A**3-27*B**2)*inv(27*D)))%q==0
    irreducible=all((v**3+A*v+BJ)%q!=0 for v in range(q))
    assert irreducible==(pow(J,(q-1)//3,q)!=1)
    return degree,irreducible

counts={}
for q in (7,13,19,31,37,43,61):
    c=next(x for x in range(2,q) if pow(x,(q-1)//3,q)!=1)
    z=pow(c,(q-1)//3,q)
    for T,k,d,j in product(range(1,6),range(1,5),range(3),range(1,6)):
        kind=scale_cubics(q,T,k,d,j)
        if kind is not None:
            counts[kind]=counts.get(kind,0)+1
print("Radical tests by Fourier exponent of rho and irreducibility of J",sorted(counts.items()))
assert len(counts)==6

def p(e):
    return (e[1]+2*e[2])%3

N=0
for e,f,b,a in product(product(range(3),repeat=3),product(range(3),repeat=3),range(3),range(3)):
    # sigma(e,b) tau(f,a), coefficients in F3
    g=[(f[i]+e[(i+a)%3])%3 for i in range(3)]
    assert (-p(g)+p(e)+p(f)-a*sum(e))%3==0
    u=f
    changed=[(e[i]+u[i]-u[(i+b)%3])%3 for i in range(3)]
    assert (p(changed)-p(e)-b*sum(u))%3==0
    N+=1
print("Lift and relabelling tests",N)



# Additional tests of normic.md and secondary.md
def dot2(u):
    return (u[0]*u[1]+u[1]*u[2]+u[2]*u[0])%q

def N(u):
    return (u[0]*u[1]*u[2])%q

def curve(pt):
    return (N(pt[:3])-HH(*pt[3:]))%q

def HH(s,t):
    return (p*s**3 + s*t*t + r*t**3)%q

def vecadd(u,v):
    return tuple((a+b)%q for a,b in zip(u,v))

def scaled(a,u):
    return tuple(a*b%q for b in u)

def residual(P,v):
    # Independent coefficient expansion by finite differences, valid q>3.
    F3 = curve(v)
    m1=curve(vecadd(P,v))
    m2=curve(vecadd(P,scaled(-1,v)))
    assert curve(P)==0
    assert (m1-m2-2*F3)%q==0
    F2=(m1+m2)*inv(2)%q
    return vecadd(scaled(F3,P),scaled(-F2,v))

n_tangent=0
for q in (31,37,43,61):
    p=5
    r=8
    for s,theta,alpha in product(range(1,12),range(1,10),range(1,9)):
        a=HH(s,1)
        if a==0:
            continue
        e=(1,alpha,-1-alpha)
        if N(e)==0 or dot2(e)==0:
            continue
        R=tuple((1-u*dot2(e)*inv(N(e)))%q for u in e)
        assert N(R)==1 and sum(R)%q==3
        Q=(1,1,a,s,1)
        P=tuple(Q[i]*inv(R[i])%q for i in range(3))+(s,1)
        v=vecadd(Q,scaled(-1,P))
        assert curve(v)==a*N(tuple(u-1 for u in R))%q!=0
        W=residual(P,v)
        assert W==scaled(curve(v),Q)
        assert residual(P,vecadd(v,scaled(theta,P)))==W
        assert residual(scaled(theta,P),scaled(theta,v))==scaled(theta**4,W)
        assert curve(W)==0
        n_tangent+=1
print("Tangent and scale tests",n_tangent)

def hmul(A,B):
    u,v,z,e=A
    a,b,d,f=B
    return ((u+e*a)%3,(v+e*b)%3,(z+d-u*e*b)%3,e*f)

g=list(product(range(3),range(3),range(3),(-1,1)))
for A,B,C in product(g,g,g):
    assert hmul(A,hmul(B,C))==hmul(hmul(A,B),C)
for z in range(3):
    for a in g:
        inverse=next(t for t in g if hmul(a,t)==(0,0,0,1))
        b=hmul(a,hmul((0,0,z,-1),inverse))
        assert hmul(b,b)==(0,0,2*z%3,1)
print("Central group law tests",len(g)**3,"and",len(g)*3,"conjugations")



# Plane incidence and affine descent in plane.md
def perm_sigma(j,pt):
    a,n=pt
    return ((a+1)%3,(n+j+(0,-1,1)[a])%3)
def perm_tau(pt):
    a,n=pt
    return ((1,0,2)[a],n)
def line(i,l):
    return {(0,l%3),(1,(l-i)%3),(2,(l+i)%3)}
def transl(u,pt):
    a,n=pt
    return (a,(n+u)%3)
P9=list(product(range(3),repeat=2))
for j in range(3):
    for pt in P9:
        s1=perm_sigma(j,pt)
        s2=perm_sigma(j,s1)
        assert perm_sigma(j,s2)==pt
        assert perm_tau(perm_tau(pt))==pt
        if not j:
            assert perm_tau(perm_sigma(j,perm_tau(pt)))==s2
    for i,l in P9:
        assert {perm_sigma(j,t) for t in line(i,l)}==line(i+1,l+i+1+j)
        assert {perm_tau(t) for t in line(i,l)}==line(-i,l-i)
        for k in range(3):
            assert {transl(k,t) for t in line(i,l)}==line(i,l+k)
    rows=[]
    for l in range(3):
        cnt={pt:0 for pt in P9}
        section=line(0,l)
        for a in range(3):
            for pt in section:
                cnt[pt]+=1
            section={perm_sigma(j,t) for t in section}
        rows.append([cnt[(0,n)] for n in range(3)])
    assert (rows[0][0]*rows[1][1] - rows[0][1]*rows[1][0])%3 != 0
    assert all(sum(row[i] for row in rows)%3==0 for i in range(3))
    print("Plane shift",j,"and multiplicity rows",rows)



# Proposition 10.1. All its finite numerical assertions.
from math import isqrt
def roots(f,p):
    return [i for i in range(p) if f(i)%p==0]

q=1009
assert all(q%d for d in range(2,isqrt(q)+1))
assert q%3==1
H=lambda t:t**3-61*t+183
G=lambda t:H(t)-1
J=lambda x:x**3-549*x+8662  # 27 J(x/3)
assert 4*61**3-27*183**2==61**2
assert J(0)==27*183+61**2
assert roots(G,3)==roots(J,11)==[]
assert roots(H,3)==[0,1,2]
assert G(0)%2==G(1)%61==0
assert H(0)*G(0)%5
assert roots(H,q)==[540,637,841]
assert roots(G,q)==[917]
assert (3*917**2-61)%q
assert (-3*917**2+244)%q==77 and pow(77,(q-1)//2,q)==q-1
ratio=(917-637)*pow(917-841,-1,q)%q
assert ratio==163 and pow(ratio,(q-1)//3,q)==374
f=61*q
D=lambda t:t**3-f*t+69*f
assert f==61549 and 4*f-27*69**2==343**2
assert roots(D,3)==[0,1,2]
assert D(3)%7==0 and (3*3**2-f)%7
assert pow(23*q,20,61)==1
assert pow(3,(q-1)//3,q)==pow(61,(q-1)//3,q)==1
print("Proposition 10.1 at q =", q, "H roots", roots(H,q), "G roots", roots(G,q),
      "ratio", ratio, "cubic residue character", pow(ratio,(q-1)//3,q))
print("All checks passed")
