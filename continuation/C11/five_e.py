from five_abcheck import *
from five_bfix import vertical,rep
from five_bpoly import bsample
from five_bpencil import exact
@lru_cache(None)
def newfix(pr,l):
    k,e,h,v,i,j,q,w,A,B,theta=pr
    vals=[0]
    for r,b,m in rep(l):
        E=h-m-sum(map(abs,r[:3]))-3*b
        L=list(vertical(pr,r,b,m))
        L[1]=L[1]+(E//3,)
        vals.append(1+sum(min(t) for t in L))
    return max(vals)
def evalf(M,b,c,p):
    R=[[] for i in range(6)];z=0
    for i,u in enumerate(b):
        for j in range(i,len(b)):
            w=u*c[j]+(b[j]*c[i] if i!=j else 0)
            R=[add(a,scale(t,w,p),p) for a,t in zip(R,M[z])];z+=1
    return R
def solve(W,B,p):
    out=[]
    for w in W:
        K=kernel(list(zip(*B,w)),len(B)+1,p)
        assert len(K)==1 and K[0][-1]!=0
        out.append([(-v*pow(K[0][-1],-1,p))%p for v in K[0][:-1]])
    return out
def oddcheck(old):
    tests=Counter()
    for frame in bsample(old.keys(),24):
        pr,l,n,(p,z),B,x,y=frame
        W=old[pr,l,n]
        X=solve(W,B,p)
        M=polys(frame);Q=[evalf(M,b,c,p) for i,b in enumerate(X) for c in X[i:]]
        g=[]
        for a in Q[0]:g=gcd(g,a,p)
        assert g
        norm=[div(a,g,p)[0] for a in Q[0]]
        f=next(i for i,t in enumerate(norm) if t)
        for q in Q:assert all(mul(a,norm[f],p)==mul(b,q[f],p) for a,b in zip(q,norm))
        t=len(odd(discr(norm,p),p))-1
        if t<=10:print('odd fail',pr,l,n,len(B),len(W),t)
        tests[t]+=1
    return tests
def filtered():
    for frame in absample(large(),24):
        pr,l,n,(p,z),B,x,y=frame
        assert len(x)==24
        assert all(U-L<24 for w,t,L,U,E in limits(pr,l))
        W,h=check(frame)
        assert h[0]==len(B) and h[2]==h[1]
        yield pr,l,n,B,W
def main():
    stats=Counter();old={};rest=[]
    for pr,l,n,B,W in filtered():
        f=newfix(pr,l)
        assert f<=len(W)
        if f==len(W):stats['fixed']+=1
        elif rank(pr,W)==1:stats['odd']+=1;old[pr,l,n]=W
        else:
            stats['large']+=1;rest.append((pr,l,n,B,W))
            if pr[0]<=7:print('small',pr,l,n,W)
    print(stats,'remaining k',sorted(Counter(x[0][0] for x in rest).items()))
    assert stats==Counter({'large':852,'odd':60,'fixed':28})
    counts=oddcheck(old)
    assert sum(counts.values())==60 and min(counts)>10
    print('odds',counts)
    assert [(pr,l) for pr,l,n,B,W in rest if pr[0]<=7]==[
       ((6,0,1,2,1,0,0,1,2,2,1),(0,1,-1,0)),
       ((7,1,2,0,1,1,0,1,2,2,1),(0,1,-1,0)),
       ((7,0,3,1,0,1,1,0,2,1,2),(1,1,-1,-1)),
       ((7,0,3,1,0,1,1,1,1,2,1),(1,1,-1,0)),
       ((7,0,3,1,0,1,1,0,1,2,1),(1,1,0,-1))]
    print('remaining k>=8',len(rest)-5,'vectors',len({l for pr,l,n,B,W in rest if pr[0]>=8}))
    exact()
    return [(p,l,n,W) for p,l,n,B,W in rest if p[0]>=8]
if __name__=='__main__':main()
