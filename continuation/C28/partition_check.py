"""First Laplacian and 27 phase formulas in partition.md, checked over small fields."""
from itertools import product
from collections import Counter
from sys import argv
split="--split" in argv
I=range(3)
e=(1,1,-1,-1,0);f=(1,-1,-1,1,0);g=(1,-1,1,-1,0);E=(1,1,1,1,-1)
basis=(e,f,g,E)
def dot(a,b):return sum(x*y for x,y in zip(a,b))
def N(X,L,c):
    Y=[-c*x for x in X]
    for i,j,t in L:
        i-=1;j-=1
        y=t*(X[i]-X[j]);Y[i]-=y;Y[j]+=y
    return tuple((dot(a,Y)*dot(a,a))%3 for a in basis)
for i,j,k,b,d,l,m in product(I,repeat=7):
    A=b+d-k
    # With no cover hypotheses: [A−1] and [B−D] are irrelevant for N g.
    L=[(1,4,d+i+l),(2,3,l),(1,2,b+j+m),(3,4,m),(1,5,A),(2,5,b),(4,5,d)]
    assert N(g,L,l+m)==tuple(x%3 for x in (-i+k,-j+k,-i-j+k,k))
for i,j,k in product(I,repeat=3):
    for d,a,C in product(I,repeat=3):
        Q=(i*i+(i+k)**2)*(C+d)+(j*j+(j+k)**2)*(C-d)-(i+j+k)**2*(C-d+a)-(j-i)**2*(C-d-a)-k*k*C
        assert (Q-d*(i-k)**2+a*(i-k)*(j-k))%3==0
counts=Counter()
for p in (19,31,37,43,61):
    z=next(x for x in range(2,p) if x**3%p==1)
    def inv(x):return pow(x,-1,p)
    logs={pow(z,i,p):i for i in I}
    def cl(x):return logs[pow(x%p,(p-1)//3,p)]
    Z=cl(z)
    def J(t):return cl(t-z)-cl(t-z*z)
    def L(t):return cl(t*t+t+1)
    def M(u,v,q):
        return (q**3-1)*(u*v*q-1)*(v-u)*(q-1)*inv(3*(u-1)*(u*q-1)*(v-1)*(v*q-1))
    U=[x for x in range(1,p) if x**3%p!=1]
    for u,v,q in product(U,repeat=3):
        if any(x**3%p==1 for x in (u*q,v*q,u*v*q,v*inv(u))):continue
        B=(u**3-1)*inv(u**3-inv(q**3))%p
        D=(v**3-1)*inv(v**3-inv(q**3))%p
        A=B*D*inv(q**3)%p
        P=A-B*D
        assert len(set((0,1,A,B,D)))==5
        assert P%p
        for x,y in ((u,D),(u*q,A)):assert ((x**3-1)*y*(B-1)-P)%p==0
        for x,y in ((v,B),(v*q,A)):assert ((x**3-1)*y*(D-1)-P)%p==0
        assert (((u*v*q)**3-1)*A*(B-1)*(D-1)-P*(A-1))%p==0
        assert ((v**3-u**3)*B*D*(B-1)*(D-1)-P*(B-D))%p==0
        counts['inverse']+=1
        d=cl(D-1);a=cl(A-1)+d;h=0
        if split:
            h=-cl(B)
            if cl(D) or (cl(B-1)+d-h)%3 or (cl(A-1)+cl(B-D)-d+h)%3:continue
            a-=h
        else:
            if cl(B) or cl(D) or (cl(B-1)+d)%3 or (cl(A-1)+cl(B-D)-d)%3:continue
        Ve=J(u)+J(u*q)-J(u*v*q)+J(v*inv(u))+Z
        Vf=J(v)+J(v*q)-J(u*v*q)-J(v*inv(u))
        VE=J(u)-J(u*q)+J(v)-J(v*q)-J(q)+Z
        Th=-L(u)-L(u*q)-L(v)-L(v*q)+L(u*v*q)+cl(v*v+u*v+u*u)+L(q)+cl(3)
        counts['class tuples']+=1
        if not any(x%3 for x in (Vf,VE,Th)):counts['adapted tuples']+=1
        for i,j,k in product(I,repeat=3):
            val=cl(M(u*pow(z,-i,p),v*pow(z,-j,p),q*pow(z,-k,p)))
            U=u*pow(z,-i,p)%p;V=v*pow(z,-j,p)%p;Q=q*pow(z,-k,p)%p
            X=Q*U+inv(U);Y=Q*V+inv(V);R=z*Q+z*z;S=z*z*Q+z
            assert cl((X-Y)*(R-S)*(X-R)*(X-S)*(Y-R)*(Y-S))==val
            W=J(u)-J(u*q)-J(v)+J(v*q)
            delta=cl((X-R)*(Y-S))-cl((X-S)*(Y-R))
            assert (delta-W-(i-k)*h+k*d)%3==0
            pred=d-Th+(i-k)*Ve+(j-k)*Vf+k*VE+d*(i-k)**2-a*(i-k)*(j-k)+h*k*(i-k)
            assert (val-pred)%3==0
            counts['phases']+=1
print('Laplacian and quadratic terms OK')
print(counts)
