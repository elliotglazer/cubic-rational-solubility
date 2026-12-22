"""Exact finite checks supporting positive-local, short-donor and short-lift.
These test identities and the stated counting bounds, not p-adic comparison
or global Selmer statements.
"""
from collections import Counter
from itertools import product
counts=Counter()
for p,w in ((13,3),(19,7),(31,5),(37,10),(43,6),(61,13),(67,29)):
    assert pow(w,3,p)==1 and w!=1
    mu=[pow(w,i,p) for i in range(3)]
    log={a:i for i,a in enumerate(mu)}
    def cl(x): return log[pow(x%p,(p-1)//3,p)]
    def rat(x,y): return x*pow(y,-1,p)%p
    D=w-w*w
    Z=cl(w)
    def AA(R,S):
        T=rat(S,R)
        dr,ds,dt=[cl(1-w*x)-cl(1-w*w*x)-Z for x in (R,S,T)]
        H=cl(D*(R-S))-cl(R-1)-cl(S-1)
        return dr-ds-dt,dr+ds,H,dr,ds,dt
    for R,S in product(range(1,p),repeat=2):
        r,s=R**3%p,S**3%p
        if len({r,s,1})!=3: continue
        y=rat(1-s,r-s)
        x=y*r%p
        if cl(x-y): continue
        A,B=cl(y),cl(y-1)
        I,J,H,dr,ds,dt=AA(R,S)
        a,b=R-1,S-1
        F1,F2,F3=3+3*a+a*a,3+3*b+b*b,3+3*a+3*b+a*a+a*b+b*b
        assert (F1*F2-3*F3-6*a*b-3*a*b*(a+b)-a*a*b*b)%p==0
        assert (H-cl(F1)-cl(F2)+cl(F3)+cl(3))%3==0
        counts['H diagonal']+=1
        for k,l in product(range(3),repeat=2):
            i,j,h,*_=AA(R*mu[k]%p,S*mu[l]%p)
            assert (i-I+(k+l)*(A-B))%3==0
            assert (j-J-k*A-l*B)%3==0
            assert (h-H+(l-k)*dt-k*dr-l*ds-(k+l)*(l*A+k*B))%3==0
            counts['adapted phase']+=1
    for y in range(2,p):
        def R(T): return rat(T*(T-1),T-y)
        def E(T): return cl(T*(T-1))
        def F(T): return cl(T)-cl(T-1)
        for T in range(2,p):
            if T==y: continue
            r=rat(y,T)
            assert R(r)*R(T)%p==1
            # T'/(T'-1)=y/(y-T), T'(T'-1)=y(y-T)/T²
            assert (F(r)+E(T)-cl(y)-cl(R(T)))%3==0
            assert (E(r)+F(T)-cl(y)+cl(R(T)))%3==0
            counts['reciprocal samples']+=1
for k,d in product(range(50),range(6,70)):
    if k==2 or (k-d)%3: continue
    if d==6 and k==0: continue
    D=d+k-2
    L=max(1,k-2)
    m=D-L
    assert m>=6 or (k,d,m)==(1,7,5)
    counts['short-cover bounds']+=1
for e in range(3,600,6):
    q,w=(e+1)//2,(e-1)//2
    j1=range(1,3*e,3)
    j2=range(2,3*e,3)
    assert sum(j%2 for j in j1)==sum(1-j%2 for j in j2)==q
    assert sum(1-j%2 for j in j1)==sum(j%2 for j in j2)==w
    low_e=[j for j in j1 if j%2==0 and j<2*e]
    low_f=[j for j in j2 if j%2==1 and j<2*e]
    assert len(low_e)==len(low_f)==e//3
    assert not set(low_e).intersection(j+e for j in low_f)
    assert not set(low_f).intersection(j+e for j in low_e)
    for l,km in product((3,9,27,81),range(10)):
        if (l-3)//2<km: continue
        for M in (1,2,4,50):
            n=4*M+e*l
            dE=1-(n+1)//2+2*M+q*l-1-km
            dec=dE-1
            assert dec==(l-3)//2-km
            for long,dx in ((4*q*l-2,l),(2*e*l-2,-l)):
                dM=2-(2*n+1)+8*M+long-2*km-2*dec
                assert dM==2+dx and dM%2==1
                counts['index schedule']+=1
# Residual coordinate shift preserving the split block.
for g,c,k in product((1,-1),(1,-1),range(3)):
    n,l=-k*g*c,k*k*g*c
    assert (g*k+n*c)%3==0 and (g*k*k+2*l*c)%3==0
    for a,b in product(range(3),repeat=2):
        # Old skew top (b,-a,0) becomes (b+ka,-a,*).
        m1,m2=b+k*a,-a
        assert (m1+k*m2-b)%3==0 and (a*m1+(b+k*a)*m2)%3==0
        counts['long tilt']+=1
print(dict(counts))
