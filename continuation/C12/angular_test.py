"""Exact finite checks of C12 angular.md (62)--(70), hierarchy.md and preserve.md."""
from itertools import product, combinations
from collections import defaultdict
from random import Random
from quadratic_test import e,I,scale,plus,smul,add,apply,beta,B

A3=range(3)
wlist=((0,1,0),(0,0,1))
axes=tuple(tuple(int(i==j) for j in range(5)) for i in range(5))
signs=(1,-1,1)
eye3=[(1,0,0),(0,1,0),(0,0,1)]
zero3=(0,0,0)

def check_forms():
    """Use generators for all degree <=2 polynomials in nine B coefficients."""
    choices=[(0,)*9]
    for i in range(9):
        for t in (1,2): choices.append(tuple(t*int(j==i) for j in range(9)))
    for i,k in combinations(range(9),2):
        choices.append(tuple(int(j in (i,k)) for j in range(9)))
    count=0
    for params,w in product(choices,wlist):
        Bs=(B(1,0,*params[:3]),B(0,0,*params[3:6]),B(0,1,*params[6:]))
        A,L,C=(apply(b,w) for b in Bs)
        E,F,H=(A[2]+C[1])%3,L[2],L[1]
        def D(g):
            return add(smul(g[0],I),*(smul(i,b) for i,b in zip(g[2:],Bs)))
        def X(g):
            return (g[1],g[3],0)
        def T(g):
            return plus(scale(g[1],w),scale(-g[3],A),scale(-g[2],L))
        def alt(g,h,u,v):
            return (g[u]*h[v]-g[v]*h[u])%3
        def dt(g,h):
            return (2*(E*alt(g,h,2,4)+H*alt(g,h,2,3)-F*alt(g,h,4,3)))%3
        def rc(g,h):
            return (g[4]*(E*h[3]+F*h[2]))%3
        def rt(g,h):
            return -H*g[3]*h[2]%3
        def R(g,h,k):
            d=D(g)
            return (g[1]*rc(h,k)+g[0]*rt(h,k)
                    -(H*(d[1][1]-g[0])+F*d[1][2])*h[3]*k[2]
                    +beta(apply(d,X(h)),T(k)))%3
        def m(g,a):
            return ((E+a*F)*g[4] if a else -H*g[3])%3
        def dq(g,h,a):
            return (a*rc(g,h)+rt(g,h)-a*a*dt(g,h)+(g[2]+a*g[3])*m(h,a))%3
        def q(g,a):
            return -2*dq(g,g,a)%3
        for g,h in product(axes,repeat=2):
            v=beta(apply(D(g),e),apply(D(h),w))
            u=beta(apply(D(h),e),apply(D(g),w))
            assert dt(g,h)==2*(v-u)%3
            diff=lambda g,h: beta(X(g),T(h))+rt(g,h)
            assert (diff(g,h)-diff(h,g))%3==0
            diff=lambda g,h: beta(apply(D(g),e),T(h))-beta(apply(D(g),w),X(h))-rc(g,h)
            assert (diff(g,h)-diff(h,g))%3==0
            for a in A3:
                assert dq(g,h,a)==dq(h,g,a)
                assert (q(g,a)+q(h,a)-q(plus(g,h),a))%3==dq(g,h,a)
        Q1=defaultdict(int)
        Q2=defaultdict(int)
        RR={}
        for ijk in product(range(5),repeat=3):
            coef=R(*(axes[i] for i in ijk))
            if not coef: continue
            assert max(ijk)>=2
            RR[ijk]=coef
            i,j,k=ijk
            while i>j or j>k:
                if i>j:
                    Q1[i,j,k]-=coef
                    i,j=j,i
                else:
                    Q2[i,j,k]+=coef
                    j,k=k,j
                coef=-coef
            if i==j: Q1[i,j,k]-=2*coef
            elif j==k: Q2[i,j,k]+=2*coef
        recovered=defaultdict(int)
        for (i,j,k),v in Q1.items():
            recovered[i,j,k]-=v
            recovered[j,i,k]-=v
        for (i,j,k),v in Q2.items():
            recovered[i,j,k]+=v
            recovered[i,k,j]+=v
        assert RR=={w:v%3 for w,v in recovered.items() if v%3}
        def Q(g,h):
            return (sum(v*g[i]*g[j]*h[k] for (i,j,k),v in Q1.items())
                    +sum(v*g[i]*h[j]*h[k] for (i,j,k),v in Q2.items()))%3
        for a in A3:
            def phi(t,z):
                return (t,a*t%3,-a*z%3,z if a else 0,0 if a else z)
            for g in map(lambda p: phi(*p),product(A3,repeat=2)):
                assert X(g)==scale(a,apply(D(g),e))
                assert T(g)==scale(a,apply(D(g),w))
            def residue(g,h):
                dg=D(g)
                return (2*a*a*beta(apply(dg,apply(dg,e)),apply(D(h),w))
                        +Q(g,h)+g[0]*q(h,a))%3
            def potential(t,x):
                return -residue(phi(t,0),phi(0,x))%3
            for t,x,u,y in product(A3,repeat=4):
                r=residue(phi(t,x),phi(u,y))-residue(phi(0,x),phi(0,y))
                assert r%3==(potential(t,x)+potential(u,y)-potential((t+u)%3,(x+y)%3))%3
                count+=1
    print("Angular tensor, phase and local cubic tests:",count)

def hierarchy():
    rng=Random(219)
    count=[0,0]
    for p in (7,13,19,31,37,43,61,67,73,79,97):
        j=next(i for i in range(p) if (i*i+3)%p==0)
        z=(j-1)*pow(2,-1,p)%p
        inv=lambda x: pow(x,-1,p)
        div=lambda x,y: x*inv(y)%p
        for case in range(2):
            for _ in range(100):
                q,qb,s,sb=(rng.randrange(1,p) for _ in range(4))
                u,ub,v,vb=(pow(t,3,p) for t in (q,qb,s,sb))
                if case==0:
                    b1,b2=div(qb,q),div(sb,s)
                    f,g,h=div(u-ub,2*j),div(v-vb,2*j),div(v*ub-vb*u,2*j)
                    ns=(div(-2*j*f,u),div(-2*j*g,v),div(-2*j*h,v*ub))
                else:
                    b1,b2=div(-sb,q),div(-qb,s)
                    f,g,h=(u+vb)%p,(ub+v)%p,(u*ub-v*vb)%p
                    ns=(div(-f,u),div(-g,v),div(h,v*vb))
                assert tuple((b**3-1)%p for b in (b1,b2,div(b2,b1)))==ns
                if not f*g*h: continue
                roots=[b*z**i%p for b in (b1,b2) for i in range(3)]
                assert len(set(roots))==6 and 1 not in roots
                ainv=lambda r: div(j*(1+r),r-1)
                for a,b in combinations(roots,2):
                    assert div(ainv(b)-ainv(a),2*j)==div(a-b,(a-1)*(b-1))
                count[case]+=1
    print("Hierarchy checksum, both chart signs:",count)

def permutation():
    rng=Random(1229)
    group=list(product(A3,repeat=3))
    def V(g,a): return ((g[1]+a*g[0])%3,a*g[2]%3)
    labels=[(g,a) for g in group for a in (1,2,0)]
    def A(x,g):
        return plus(*(scale(-x[h,a],V(h,a)) for h,a in labels),
                    (sum(x.values())*g[1],0))
    for g,h in product(group,repeat=2):
        x,y,p=({i:rng.randrange(3) for i in labels} for _ in range(3))
        xy={(i,a):(x[i,a]+y[plus(i,scale(-1,g)),a])%3 for i,a in labels}
        dA=plus(A(x,g),A(y,h),scale(-1,A(xy,plus(g,h))))
        assert dA==((g[0]*sum(a*y[i,a] for i,a in labels)-sum(x.values())*h[1])%3,
                    g[2]*sum(a*y[i,a] for i,a in labels)%3)
        phase={(i,a):(p[plus(i,scale(-1,g)),a]-p[i,a])%3 for i,a in labels}
        assert A(phase,g)==plus(*(scale(-p[i,a],V(g,a)) for i,a in labels))
    print("Permutation cochain and phase tests:",len(group)**2)

if __name__=="__main__":
    check_forms()
    hierarchy()
    permutation()
