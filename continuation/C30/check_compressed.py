"""C30 compressed first-lift checks, without external packages."""
from itertools import product,combinations,combinations_with_replacement
from random import Random
field=range(3)
def ident(n):return [[int(j==i) for j in range(n)] for i in range(n)]
def transpose(A):return list(zip(*A))
def matmul(A,B):
    T=transpose(B)
    return [[sum(x*y for x,y in zip(row,col))%3 for col in T] for row in A]
def add(A,B,scale=1):return [[(a+scale*b)%3 for a,b in zip(row,col)] for row,col in zip(A,B)]
def mult(A,x):return [[a*x%3 for a in row] for row in A]
def rank(A):
    A=[list(row) for row in A];r=0
    for j in range(len(A[0])):
        k=next((i for i in range(r,len(A)) if A[i][j]%3),None)
        if k is None:continue
        A[r],A[k]=A[k],A[r]
        A[r]=[a*A[r][j]%3 for a in A[r]]
        for i in range(r+1,len(A)):
            b=A[i][j]%3
            if b:A[i]=[(x-b*y)%3 for x,y in zip(A[i],A[r])]
        r+=1
    return r
def dot(a,b):return sum(x*y for x,y in zip(a,b))%3
def rot(v):
    t=[-v[0],v[1],0]
    A=ident(5)
    for i in field:
       A[1+i][0]=t[i]
       A[4][1+i]=-v[i]
    A[4][0]=dot(v,t)
    return mult(A,1)
def sig(chi,delta):
    A=ident(5)
    if delta==-1:A[1],A[2]=A[2],A[1]
    for i in (1,2,3):A[i]=[x*chi*delta for x in A[i]]
    A[-1][-1]=delta
    return mult(A,1)
V=[rot((1,1,1)),rot((1,-1,0)),sig(-1,1),sig(1,-1)]
M=[[r[1:] for r in A[1:]] for A in V]
def dual(mats):
    return [transpose(matmul(A,A) if i<2 else A) for i,A in enumerate(mats)]
def tensor(mats,sym):
    n=len(mats[0]);pairs=list((combinations_with_replacement if sym else combinations)(range(n),2))
    out=[]
    for A in mats:
        mat=[]
        for i,j in pairs:
            row=[]
            for a,b in pairs:
                x=A[i][a]*A[j][b]
                if i!=j:x+=(1 if sym else -1)*A[j][a]*A[i][b]
                row.append(x%3)
            mat.append(row)
        out.append(mat)
    return out
def cohom(mats):
    n=len(mats[0]);I=ident(n)
    # Restrict to A, average over the two sign involutions.
    # A-cocycle has independent columns X(u),X(a) with cX(x)=X(cx).
    eq=[]
    def block(B,i):
        return [([0]*n+list(row) if i else list(row)+[0]*n) for row in B]
    for i in range(2):
        A=mats[i]
        eq+=block(add(add(I,A),matmul(A,A)),i)
        for j in range(2,4):
            eq+=block(add(mats[j],I if (i==0 and j==3) else add(I,A),-1),i)
    eq+=add(block(add(mats[1],I,-1),0),block(add(mats[0],I,-1),1),-1)
    # fixed vectors and sign-fixed vectors determine averaged coboundaries.
    rel=[add(A,I,-1) for A in mats]
    allinv=n-rank(sum(rel,[]));sinv=n-rank(sum(rel[2:],[]))
    return allinv,2*n-rank(eq)-(sinv-allinv)
for name,G,expectedH0,expectedH1 in [('affine linear dual',dual(V),1,3),
       ('symmetric square',tensor(dual(M),True),4,0),
       ('first alternating',tensor(dual(M),False),0,None),
       ('affine alternating',tensor(dual(V),False),1,None)]:
    if 'alternating' in name:G[2]=mult(G[2],-1)
    h0,h1=cohom(G)
    print(name,'invariants',h0,'H^1',h1)
    assert h0==expectedH0
    if expectedH1 is not None:assert h1==expectedH1
# Verify existence of the all-centre affine action and exact group size.
def group(mats):
    G=[ident(len(mats[0]))]
    for A in G:
        for B in mats:
            C=matmul(A,B)
            if C not in G:G.append(C)
    return G
G=group(V)
assert len(G)==36
centres=[(1,)+x for x in product(field,repeat=4)]
for v in centres:
    stab=[g for g in G if tuple(dot(j,v) for j in g)==v]
    assert len(stab) in (1,2,4)
print('81 centre stabilizers of orders prime to three')
# Check (2) as a formal polynomial in h-related scalar pairings.
rng=Random(3609)
def vec():return [rng.randrange(3) for _ in range(4)]
def plus(*v):return [sum(t)%3 for t in zip(*v)]
def times(x,v):return [x*t%3 for t in v]
def form(M,v,w):return dot([dot(row,w) for row in M],v)
for j in range(2048):
    chi=rng.choice([1,-1])
    a,b,n,p,f=vec(),vec(),vec(),vec(),vec()
    # a=eta(g), b=rho(g)eta(j), n=xi(g), p=chi(g)rho(g)xi(j), f=f(g)b
    phi=rng.randrange(3)
    t=plus(f,times(phi,b))
    H=[vec() for _ in range(4)];H=add(H,transpose(H))
    h=lambda v,w:form(H,v,w)
    # h_1 cancels identically, and h(p,b) is the transported 0-coboundary term.
    dp=h(n,a)+h(p,b)-h(plus(n,p,t),plus(a,b))
    cup=h(a,plus(p,t))-h(n,b)
    left=2*(-2*phi*h(b,b)-h(n,b))
    right=cup+dp+h(f,b)
    assert (left-right)%3==0
print('2048 self-cup comparisons')
for t in product(field,repeat=3):
    def wedge(x,y):return [(x[i]*y[j]-x[j]*y[i])%3 for i,j in combinations(field,2)]
    assert wedge([1,-1,0],t)!=[0,0,0] or wedge([1,1,1],t)!=wedge([1,1,1],[0,0,1])
print('No first-order correction of the scalar cross term')
# The formal generator acts by multiplication by zeta in Z[zeta]/9.
# Scalar q=1+3k is the higher cyclotomic action and R=1+lambda*d.
def act(w,i):
    x,y=w
    for j in range(i%3):
        x,y=-y,x-y
    return (x%9,y%9)
def diff(v,w):return ((v[0]-w[0])%9,(v[1]-w[1])%9)
def B(v,w):return (v[0]*w[1]-v[1]*w[0])%9
for x,y,k,d,i,j in product(range(9),range(9),field,field,field,field):
    q=1+3*k
    w=(x,y)
    r=((1+d)*x-2*d*y,2*d*x+(1-d)*y)
    s=act(w,i); t=act(w,j); v=act(w,i+j); rs=act(r,i)
    assert (B(diff(w,s),diff(s,v))-B(w,s)-B(w,t)+B(w,v))%9==0
    normalized=B(diff(w,s),diff(s,rs))-B(diff(w,r),diff(r,rs))-(1-q)*B(w,s)
    assert (normalized-(q*B(w,s)-B(r,rs)))%9==0
    assert normalized%3==0
print('6561 normalized scalar commutators and scalar primitives modulo nine')
