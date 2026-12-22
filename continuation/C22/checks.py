"""Independent F_3 checks for the joint annihilator in prism.tex.
All vectors are columns. No Sage, NumPy or external dependencies.
"""
from itertools import product
from collections import deque

def std(n,i):
    return tuple(int(i==j) for j in range(n))
def sub(a,b):
    return tuple((x-y)%3 for x,y in zip(a,b))
def add(a,b):
    return tuple((x+y)%3 for x,y in zip(a,b))
def sm(c,v):
    return tuple(c*x%3 for x in v)
def dot(a,b):
    return sum(x*y for x,y in zip(a,b))%3
def trans(A):
    return tuple(zip(*A))
def mul(A,x):
    return tuple(dot(row,x) for row in A)
def mm(A,B):
    return tuple(mul(trans(B),a) for a in A)
def rows(v,k):
    return tuple(v[i:i+k] for i in range(0,len(v),k))
def flat(M):
    return tuple(x for row in M for x in row)
def echelon(rs):
    piv={}
    for row in rs:
        a=list(row)
        for i in range(len(a)):
            if a[i]%3==0: continue
            c=a[i]%3
            if i in piv:
                t=piv[i]
                for j in range(i,len(a)):
                    a[j]=(a[j]-c*t[j])%3
            else:
                piv[i]=sm(c,a)
                break
    return piv
def rank(rs):
    return len(echelon(rs))
def null(rs,n):
    A=echelon(rs)
    for i in range(n):
        if i not in A:
            v=list(std(n,i))
            for j in sorted(A,reverse=True):
                v[j]=-dot(A[j],v)%3
            yield tuple(v)
def diag(sig):
    return tuple(sm(x,std(len(sig),j)) for j,x in enumerate(sig))
def inv(A):
    # Only for orthogonal linear parts of affine transformations.
    d=len(A)-1
    R=trans(tuple(row[1:] for row in A[1:]))
    eta=tuple(row[0] for row in A[1:])
    return (std(d+1,0),)+tuple(((-v)%3,)+r for r,v in zip(R,mul(R,eta)))
def affine(R,eta):
    return (std(len(R)+1,0),)+tuple((t,)+r for t,r in zip(eta,R))
def generators(which):
    if which=='translation':
        d=3
        I=diag((1,)*d)
        return [(affine(I,std(d,i)),1) for i in range(d)] + [(affine(diag((2,2,1)),(0,)*d),2)]
    if which=='permutation':
        d=4
        Ps=((1,2,0,3),(0,2,1,3))
        return [(affine(tuple(sm(s if i==3 else 1,std(d,j)) for i,j in enumerate(p)),std(d,3) if s==1 else (0,)*d),s) for p,s in zip(Ps,(1,2))]
    raise ValueError(which)
def linear(g):
    return tuple(row[1:] for row in g[0][1:])
def output(g,m):
    return tuple(sm(g[1]**(m+1),r) for r in linear(g))
def hom_action(g,m):
    d=len(g[0])-1
    return tuple(tuple(a*b%3 for a in u for b in v) for u in output(g,m) for v in trans(inv(g[0])))
def group_cochains(gs,m):
    # Solve cocycle equations on all left-generator Cayley edges.
    d=len(gs[0][0])-1; N=d*(d+1)
    n=N*len(gs)
    ident=(diag((1,)*(d+1)),1)
    sym=(-1)**(m+1)
    H={g:hom_action(g,m) for g in gs}
    Y={g:tuple(std(n,N*i+j) for j in range(N)) for i,g in enumerate(gs)}
    Z={ident:((0,)*n,)*N}
    q=deque((ident,)); rel=[]
    for g in gs:
        for i in range(d):
            for j in range(i,d):
                rel.append(sub(Y[g][i*(d+1)+j+1],sm(sym,Y[g][j*(d+1)+i+1])))
    while q:
        h=q.popleft()
        for g in gs:
            gh=(mm(g[0],h[0]),g[1]*h[1]%3)
            Q=tuple(add(u,v) for u,v in zip(Y[g],mm(H[g],Z[h])))
            if gh in Z: rel.extend(sub(u,v) for u,v in zip(Z[gh],Q))
            else:
                Z[gh]=Q
                q.append(gh)
    nb=tuple(null(rel,n))
    zs={g:tuple(rows(mul(zz,v),d+1) for v in nb) for g,zz in Z.items()}
    return zs
def stress(zs,m,depth_two=False):
    # Independent rows for the constraints on h. Compute the extra rank of
    # adjoining the evaluations of a basis of Z^1(R_m) to these rows.
    d=len(next(iter(zs))[0])-1
    w=((0,)*d,)+tuple(std(d,i) for i in range(d)); r=tuple((1,)+v for v in w)
    a=r if depth_two else tuple(std(d,i) for i in range(d))
    zz=[]
    n=len(a)*(d+1)*2
    for g,zym in zs.items():
        back=inv(g[0]) if depth_two else trans(output(g,m))
        for i,u in enumerate(a):
            left=mul(back,u)
            if depth_two: left=sm(g[1],left)
            for j,t in enumerate(r):
                right=mul(g[0],t)
                alpha=flat(tuple(sm(int(i==k),right) for k in range(len(a))))
                beta=flat(tuple(sm(int(j==k),left) for k in range(d+1)))
                if depth_two:
                    vals=tuple((dot(mul(Z,right),u[1:])-u[0]*dot(mul(Z,std(d+1,0)),right[1:]))%3 for Z in zym)
                else:
                    vals=tuple(dot(mul(Z,right),u) for Z in zym)
                zz.append(alpha+beta+vals)
    return rank(zz)-rank(v[:n] for v in zz)
def ordinary(zs,m):
    # Determine the image in dS of the joint annihilator first on the hub,
    # then with all ordinary paths. Eliminate arbitrary old error readings.
    d=len(next(iter(zs))[0])-1; N=d*(d+1)
    w=((0,)*d,)+tuple(std(d,i) for i in range(d))
    eps=(-1)**(m+1)
    S=tuple(std(2*N,i) for i in range(N))
    v=tuple(std(2*N,N+i) for i in range(N))
    def symmetry(M):
        return [sub(M[i*(d+1)+j+1],sm(eps,M[j*(d+1)+i+1])) for i in range(d) for j in range(i,d)]
    cob=[];sym=[];tests=[]
    for g in zs:
        ds=tuple(sub(x,y) for x,y in zip(mm(hom_action(g,m),S),S))
        cob.extend(ds); sym.extend(symmetry(ds))
    def apply_S(dv):
        return tuple(mul(trans(u), (0,)+dv) for u in rows(S,d+1))
    def endpoint(dv,e):
        return (dv,tuple(sub(u,t) for u,t in zip(e,apply_S(dv))))
    V=rows(v,d)
    basis=[endpoint(w[i],tuple(sub(u,t) for u,t in zip(V[i],V[0]))) for i in range(1,d+1)]
    for j,u in enumerate(w):
        for i,t in enumerate(w):
            tests.append(endpoint(sub(u,t),tuple(sub(x,y) for x,y in zip(V[j],V[i]))))
        for g in zs:
            gu=mul(g[0],(1,)+u)[1:]
            tests.append(endpoint(sub(gu,u),tuple(sub(x,y) for x,y in zip(mm(output(g,m),V[j]),V[j]))))
    all_eq=list(sym)
    for da,ea in basis:
        for db,eb in tests:
            all_eq.append(add(mul(trans(eb),da),sm((-1)**m,mul(trans(ea),db))))
    return (rank(cob)-rank(sym),rank(cob)-rank(all_eq)+rank(row[N:] for row in all_eq),
            rank(cob+symmetry(S))-rank(symmetry(S)))
def run():
    for label in ['translation','permutation']:
        gs=generators(label)
        for m in (3,4):
            zs=group_cochains(gs,m)
            nz=len(next(iter(zs.values())))
            hubdet=stress(zs,m)
            hub,joint,good=ordinary(zs,m)
            assert nz-hubdet==hub and joint==good
            if label=='translation': assert hub>joint
            print(label,'|G|',len(zs),'m',m,'Z^1',nz,'hub annihilator',hub,'joint annihilator',joint,'signed B^1',good)
            if m==4:
                dep=stress(zs,2,True)
                assert nz-dep==good
                print(label,'m 2 alternating annihilator',nz-dep)
if __name__=='__main__': run()
