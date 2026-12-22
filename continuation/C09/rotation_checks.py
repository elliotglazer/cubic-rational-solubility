"""Finite algebra checks for rotation.md. These do not test global existence."""
from hashlib import sha256
from itertools import product
from pathlib import Path
from random import Random

rng=Random(7701)
totals=[0,0,0,0]
for P in range(7,260,6):
    if any(P%j==0 for j in range(2,int(P**.5)+1)): continue
    inv=[0]+[pow(j,-1,P) for j in range(1,P)]
    def div(x,y):
        assert y%P
        return (x*inv[y%P])%P
    def same(x,y):
        assert (x-y)%P==0,(P,x,y)
    def classes(x,y):
        assert x%P and y%P
        same(pow(div(x,y),(P-1)//3,P),1)
    roots={}
    for j in range(P): roots.setdefault(pow(j,3,P),[]).append(j)
    for zeta in roots[1]:
        if zeta==1: continue
        ell=2*zeta+1
        def data(a,v):
            H=(a*a+27)%P
            D=2*a*H%P
            theta=div(a+3*ell,a-3*ell)
            h0=div(a*a-9,H)
            p=div((a*a-9)**3,D*D)
            q=div(18*(a*a+3),D)
            M=(p*p*v**3+D*q)%P
            A=-3*D*p*v%P
            S=(D*M**3-A**3)%P
            T=D*S%P
            L=(a-3)*(M-3*(a+3)**3)%P
            N=(a+3)*(M+3*(a-3)**3)%P
            lam=(zeta*N+zeta*zeta*L)%P
            bar=(zeta*zeta*N+zeta*L)%P
            same(S,L**3+N**3)
            if not S: return
            chi=div(bar,lam)
            return D,theta,h0,p,q,M,A,S,T,L,N,chi,div(chi,theta)
        for a in range(1,P):
            if (a*a-9)*(a*a+27)*(a*a+3)%P==0: continue
            om=div(3-a,3+a)
            for i in (-1,1):
                zi=pow(zeta,i,P)
                omi=zi*om%P
                b=div(3*(1-omi),1+omi)
                al=div(1+om,1+omi)
                same(b+3,al*(a+3))
                same(b-3,al*zi*(a-3))
                def check(v):
                    g=data(a,v)
                    j=data(b,v*al%P)
                    if g is None:
                        assert j is None
                        return
                    D,theta,h0,p,q,M,A,S,T,L,N,chi,phi=g
                    D1,theta1,h01,p1,q1,M1,A1,S1,T1,L1,N1,chi1,phi1=j
                    same(D1,D*al**3)
                    same(theta,zeta*div(1-zeta*zeta*om,1-zeta*om))
                    same(h0,div(-om,1+om+om*om))
                    classes(theta1,theta*pow(D,i,P))
                    classes(h01,h0*pow(theta,i,P)*pow(D,-1,P))
                    same(p1,p); same(q1,q)
                    same(M1,al**3*M); same(A1,al**4*A)
                    same(S1,al**12*S); same(T1,al**15*T)
                    same(L1,al**4*zi*L); same(N1,al**4*N)
                    classes(chi1,chi*pow(S,i,P))
                    classes(phi1,phi*pow(T*D,i,P))
                    totals[0]+=1
                    return j
                check(0)
                for v in rng.sample(range(P),min(10,P)): check(v)
                for x in rng.sample(range(P),min(20,P)):
                    if (x*x-1)*(x*x+3)%P==0: continue
                    Z=div(x*(x*x-9),x*x-1)
                    Y=div(b*Z,3)
                    p=div((a*a-9)**3,(2*a*(a*a+27))**2)
                    C=div((b*x+3)*((b+3)*x-3*(b-1))*((3-b)*x-3*(b+1)),x*x-1)
                    same(div(C,27),1-b*b+(1-div(b*b,9))*Y)
                    same((Z*Z+27)*(x*x-1)**2,(x*x+3)**3)
                    totals[1]+=1
                    if div(C,p*p) not in roots: continue
                    for vi in roots[div(C,p*p)]:
                        v=div(vi,al)
                        j=check(v)
                        if not j: continue
                        D1,theta1,h01,p1,q1,M1,A1,S1,T1,L1,N1,chi1,phi1=j
                        same(phi1,div((x-ell)**3,(x+ell)**3))
                        classes(T1,D1**2*b*b*(Z*Z+27)*(b*Z+27))
                        totals[2]+=1
print("rotation and scalar checks",totals[0])
print("quotient checks",totals[1])
print("good parameter checks",totals[2])

# The order-two conjugation changes a second action digit by [diag,M].
for d,theta,tau,c,u,v,ub,uz,vz in product(range(3),repeat=9):
    M=((u,c),(-c,v))
    diag=(tau,tau+d)
    for j,k in ((0,1),(1,0)):
        assert (-theta+(diag[j]-diag[k])*M[j][k]+theta+c*d)%3==0
    # First fixed-lattice coefficients in the order y,b,z.
    th1=theta+c*d
    transformed=(d*c+th1,d*(1+ub)+th1*c,d*uz+th1*vz-d*th1)
    original=(theta,d,-d*theta)
    cob=(2*c*d,-2*c*theta,-c*d*d)
    remaining=(0,(ub+c*c)*d,uz*d+vz*th1)
    assert all((w-x-y-z)%3==0 for w,x,y,z in zip(transformed,original,cob,remaining))
    totals[3]+=1
print("first-lattice checks",totals[3])
assert min(totals)>1000
for name in ("rotation.md","rotation.tex","rotation_checks.py"):
    print(sha256(Path(name).read_bytes()).hexdigest(),name)
assert not any(t in Path("rotation.log").read_text() for t in ["Overfull", "Warning","Undefined"])
print("PASS")
