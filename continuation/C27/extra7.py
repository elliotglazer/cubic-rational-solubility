"""Find pure first sign corrections by the mixed middle map."""
from unadjusted7 import *
def build(C):
    D,rho,alpha=over(F,a,C,m)
    P,N=list(basis(C)),list(basis(C.inv()))
    V=[h for _,(h,z) in P+N]
    R=[]
    for i,(nm,(h,z)) in enumerate(P+N):
        x=1+h
        u=1+zeta**2*x-pi*alpha**(1 if i<8 else -1)*z
        R.append(frac(u,D(x),rho))
    V0=[a]+[1+a**i for i in range(1,22) if i%3 or i==21]
    V1=[x for x in V0 if valcode(x)[0]!=valcode(C)[0]]
    T=span([D(x) for x in V1],rho,63)
    assert len(T)==len(V1)
    print('base',[(valcode(v),valcode(D(v),rho,63)) for v in V1])
    B=[]
    for e in relation(V):
        h=D(1)
        for j,k in enumerate(e):
            if k:h=h*R[j]**(k if j<8 else 3-k)
        n,b,q=row(T.copy(),h,[0]*len(V1),rho,63)
        assert not b
        v=F(1)
        for j,k in enumerate(q):
            if k:v=v*V1[j]**k
        B.append(v)
    return V,B,V0

def coordinates(C):
    V,B,V0=build(C)
    G=[a**2]+[v for v in V0[1:] if valcode(v)[0]%2==0]
    M0=C*(1-C).div(15)*a
    Bm=[M0]+[root(M0*a**(3*i))-1 for i in range(7)]
    for name,gen in [('X+',V[:8]),('X-',V[8:]),('X₀',Bm),('P_X',V+B)]:
        X=span([normal(v,1) for v in gen])
        print(name,'labels',[valcode(x) for x in G])
        for i in sorted(X):
            v=X[i][0]
            n,b,q=row(span(G),v,[0]*len(G))
            assert not b
            print('grade',i,q)
    L=span(V)
    P=span(V+B)
    for i,x in enumerate(G):
        print('basis',i,'spaces',*[row(T.copy(),x)[:2] for T in (L,P,span(Bm))])
    return V,B,G,Bm
if __name__=='__main__':coordinates(C)
