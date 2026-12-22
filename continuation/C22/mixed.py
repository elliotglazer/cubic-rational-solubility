"""Check the cochain differences on single simplices using exact arithmetic.
R = Z[lambda], lambda^2=-3. sigma=(-1-lambda)/2 acts modulo 3^7.
Values have denominator 3^k according to the layer. No field packages required.
"""
from random import Random
from itertools import product
from collections import Counter
r=Random(22122026)
N=3**7
half=pow(2,-1,N)
S=[(1,0),(-half,-half),(-half,half)]
L=[((-3)**(j//2),0) if j%2==0 else (0,(-3)**(j//2)) for j in range(16)]
def rm(x,y):
    a,b=x;c,d=y
    return ((a*c-3*b*d)%N,(a*d+b*c)%N)
def ra(x,y):
    return ((x[0]+y[0])%N,(x[1]+y[1])%N)
def bar(x):
    return x[0],-x[1]
def neg(x): return -x[0],-x[1]
def digit(x,j):
    c=(-3)**(j//2)
    assert x[j%2]%c==0 and x[1-j%2]%((-3)**((j+1)//2))==0
    return x[j%2]//c%3
def small():return r.randrange(3)
def ring():return r.randrange(N),r.randrange(N)
def v():return tuple(ring() for _ in range(2))
def va(*a):return tuple((sum(x[0] for x in u)%N,sum(x[1] for x in u)%N) for u in zip(*a))
def vm(c,a):return tuple(rm(c,x) for x in a)
def vs(k,a):return vm((k,0),a)
def vn(a):return vs(-1,a)
def mixed2(f):return f(1,1)-f(1,0)-f(0,1)+f(0,0)
def mixed3(f):return mixed2(lambda i,j:f(i,j,1)-f(i,j,0))
def cube(signs):
    m=sum(signs)
    ix=[(0,1),(0,2),(1,2)]
    def family():
        al=[small() if t==1 else 0 for t in signs]
        xi=[rm(L[t],ring()) for t in signs]
        xij=[rm(L[signs[i]+signs[j]],ring()) for i,j in ix]
        def f(e):
            h=sum(a*b for a,b in zip(al,e))%3
            w=(0,0)
            for i in range(3):
                if e[i]: w=ra(w,xi[i])
            for k,(i,j) in enumerate(ix):
                if e[i]*e[j]: w=ra(w,xij[k])
            return h,w
        return f
    def coords(f):
        z={e:f(e) for e in product([0,1],repeat=3)}
        a=[];x=[];t=[]
        for i in range(3):
            h,w=z[tuple(int(i==u) for u in range(3))]
            a.append(h);x.append(digit(w,signs[i]))
        for i,j in ix:
            w=z[tuple(int(u in [i,j]) for u in range(3))][1]
            for k in [i,j]: w=ra(w,neg(z[tuple(int(u==k) for u in range(3))][1]))
            t.append((digit(w,signs[i]+signs[j])-a[i]*x[j])%3)
        w=(0,0)
        for e,(_,y) in z.items(): w=ra(w,y if sum(e)%2 else neg(y))
        digit(w,m)
        return a,x,t
    f,g=family(),family()
    a,x,t=coords(f); b,y,u=coords(g)
    def mul(e):
        i,v=f(e);j,w=g(e)
        return (i+j)%3,ra(v,rm(S[i],w))
    c,z,q=coords(mul)
    assert c==[(i+j)%3 for i,j in zip(a,b)]
    assert z==[(i+j)%3 for i,j in zip(x,y)]
    assert q==[(t[k]+u[k]+a[j]*y[i]-b[i]*x[j])%3 for k,(i,j) in enumerate(ix)]
    chi=r.choice([-1,1]);rho=r.choice([-1,1]);X=ring()
    def act(e):
        i,v=f(e);j=chi*i%3
        return j,ra(rm((rho,0),bar(v) if chi==-1 else v),rm(ra((1,0),neg(S[j])),X))
    c,z,q=coords(act)
    assert c==[chi*i%3 for i in a]
    assert z==[(chi**signs[i]*rho*x[i]-chi*a[i]*X[0])%3 for i in range(3)]
    assert q==[chi**(signs[i]+signs[j])*rho*t[k]%3 for k,(i,j) in enumerate(ix)]
def simplex(m):
    k=(m+1)//2+1
    mod=3**k
    # Alternating form of level m+1, C(u,w)=Re(bar(u)^t H w).
    a,b,c,d=small(),small(),small(),small()
    a0=1 if m%2==0 else 3
    H=(((0,a),(a0*b,c)),((-a0*b,c),(0,d)))
    def C(u,w):
        return sum(rm(bar(u[i]),rm(H[i][j],w[j]))[0] for i in range(2) for j in range(2))%mod
    z=tuple((a0*small(),small()) for _ in range(2))
    def Z(w):return sum(rm(t,x)[0] for t,x in zip(z,w))%mod
    low=tuple((small(),small()) for _ in range(2))
    def lower(w):return sum(rm(t,rm(L[2],x))[0] for t,x in zip(low,w))%mod
    def F(u,w):return C(u,vm(L[m],w))
    def G(w):return Z(vm(L[m],w))
    V,W=v(),v(); U=va(V,W,vm(L[1],v()))
    V0,W0=va(V,vm(L[1],v())),va(W,vm(L[1],v()))
    assert C(V,W)==-C(W,V)%mod
    assert F(V,W)==((-1)**(m+1)*F(W,V))%mod
    def d2(p,q,x,y,extra=0):
        # Directly from the four faces of 2 F^flat. B0=0, B1=C,
        # C12=0, C02=C01=C. The b-coboundary is -C(V,-) modulo lower.
        X=vm(S[p%3],x);Y=vm(S[(p+q)%3],y)
        v12=vm(S[p%3],V);v23=vm(S[(p+q)%3],W);v13=vm(S[p%3],U)
        return (C(X,Y)-2*C(V,y)+2*lower(y)
                +2*(1+extra)*(Z(vm(S[q%3],y))-Z(y))
                -C(v23,Y)+C(v13,va(X,Y))-C(v12,X))%mod
    p,q,h=small(),small(),small(); l,n=v(),v()
    J=va(vs(q,V),vn(l));K=va(vs(h,W),vn(n))
    if m==2:
        def f(t):
            return d2(t*p,t*q,va(V0,vm(L[1],vs(t,J)),vm(L[m],v())),va(W0,vm(L[1],vs(t,K)),vm(L[m],v())))
        actual=(f(1)+f(-1)-2*f(0))*half%mod
        Q=lambda A,B,y: -A*(G(y)+F(B,y))
        # dP = P123-P023+P013-P012, already combining first two faces.
        vv=va(V,W)
        dP=(-Q(h,vv,vn(K))+Q(q+h,vv,vn(va(J,K,vs(q,W))))-Q(q,V,vn(J)))%mod
        Omega=(F(l,n)+h*F(l,V)+q*G(n)+q*h*G(V)-h*G(l))%mod
        assert (actual+Omega-dP)%mod==0,(actual,Omega,dP)
        s,t,h2=small(),small(),small();l2,n2=v(),v()
        J2=va(vs(t,V),vn(l2));K2=va(vs(h2,W),vn(n2))
        def f(i,j,y):
            return d2(p*i+s*j,q*i+t*j,va(V0,vm(L[1],va(vs(i,J),vs(j,J2)))),
                      va(W0,vm(L[1],va(vs(i,K),vs(j,K2)))),y)
        assert (mixed3(f)-2*(q*G(K2)+t*G(K)+q*t*G(W)))%mod==0
    if m>=3:
        A,B=v(),v()
        def f(i,j,y=0):
            return d2(p*i,q*i,va(V0,vm(L[1],vs(i,J)),vm(L[m-1],vs(j,A))),
                      va(W0,vm(L[1],vs(i,K)),vm(L[m-1],vs(j,B))),y)
        dG=F(K,B)-F(va(J,K,vs(q,W)),va(A,B))+F(J,A)
        assert (mixed2(f)+dG-2*(F(l,B)+q*G(B)))%mod==0
        assert (mixed3(f)-2*q*G(B))%mod==0
    if m>=4:
        A1,B1=v(),v(); A2,B2=v(),v();t=r.randrange(2,m-1)
        def f(i,j):
            return d2(0,0,va(V0,vm(L[t],vs(i,A1)),vm(L[m-t],vs(j,A2))),
                      va(W0,vm(L[t],vs(i,B1)),vm(L[m-t],vs(j,B2))))
        assert (mixed2(f)-(-1)**t*F(A1,B2)-(-1)**(m-t)*F(A2,B1))%mod==0
if __name__=='__main__':
    count=Counter()
    for m in range(2,10):
        for _ in range(150):
            simplex(m)
            count['simplex m='+str(m)]+=1
        for s in range(1,m-1):
            for t in range(1,m-s):
                for _ in range(10):
                    cube((s,t,m-s-t));count['cube']+=1
    print(dict(count))
