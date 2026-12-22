"""Exact determinants for the degree-nine residual horizontal class."""
from nine import cases
from itertools import product
from math import gcd
from collections import Counter
from functools import cache

def rep(l,z):
    a,b,c,d=l
    def t(i,j):
        w=(z+i-j+1)%3-1
        return a+i+j,b+i+j,b+i+j,c-i,d-i,-i,c-j,-j,d-j,3*w
    return min((t(i,j) for i,j in product(range(-3,4),repeat=2)),key=lambda x:sum(abs(r) for r in x))

# arithmetic in Z[zeta]
zero=(0,0);one=(1,0)
unit=(one,(0,1),(-1,-1))
def add(x,y):return x[0]+y[0],x[1]+y[1]
def sub(x,y):return x[0]-y[0],x[1]-y[1]
def mul(x,y):
    a,b=x;c,d=y
    return a*c-b*d,a*d+b*c-b*d
def scale(x,n):return x[0]*n,x[1]*n
def norm(x):
    a,b=x
    return a*a-a*b+b*b
def div(x,y):
    a,b=x;c,d=y
    q,r=divmod(a*c-a*d+b*d,norm(y))
    p,t=divmod(b*c-a*d,norm(y))
    assert r==t==0
    return q,p
def det(M):
    M=list(map(list,M))
    n=len(M)
    prev=one
    sign=1
    for i in range(n-1):
        if M[i][i]==zero:
            j=next((a for a in range(i+1,n) if M[a][i]!=zero),None)
            if j is None:return zero
            M[i],M[j]=M[j],M[i]
            sign=-sign
        for k in range(i+1,n):
            for j in range(i+1,n):
                M[k][j]=div(sub(mul(M[i][i],M[k][j]),mul(M[i][j],M[k][i])),prev)
        prev=M[i][i]
    return scale(M[-1][-1],sign)
def deriv(P,s):
    # vector field 2W d/dZ + F'(Z) d/dW
    D=1-s*s; B=3*(s*s+2)*s
    Fp=[(2,-6*D**3*B),(5,6*B**2),(8,36*s**3)]
    Q=Counter()
    for (i,j),v in P.items():
        if i:Q[i-1,j+1]+=2*i*v
        if j:
            for a,c in Fp:Q[i+a,j-1]+=j*v*c
    return Q
@cache
def row(s,m,slot,sign,r):
    D=1-s*s
    if slot<3:Z,W,denom=D,2*D**3*(3*s*s+1),s
    elif slot<6:Z,W,denom=-(s+1),(s+1)**3*(3*s*s+3*s+1),1
    elif slot<9:Z,W,denom=-(s-1),(s-1)**3*(3*s*s-3*s+1),1
    else:Z,W,denom=0,D**3,1
    W*=sign
    assert W**2==(D**3*denom**3-3*(s*s+2)*s*Z**3)**2+4*s**3*Z**9//denom**3
    def calc(i,j):
        v={(i,j):1}
        for k in range(r):v=deriv(v,s)
        acc=zero
        for (a,b),n in v.items():
            c=n*Z**a*W**b*denom**(8+5*r-a-3*b)
            assert isinstance(c,int)
            acc=add(acc,scale(unit[(slot*a)%3],c))
        return acc
    return tuple(calc(i,0) for i in range((m+3)//2+1))+tuple(calc(i,1) for i in range((m-6)//2+1))
def witness(s,R):
    m=sum(abs(x) for x in R)
    M=[row(s,m,j,1 if a>0 else -1,r) for j,a in enumerate(R) for r in range(abs(a))]
    assert len(M)==m==len(M[0])
    return det(M)
def strip(n):
    if not n:return 0
    for p in range(2,61):
        while n%p==0:n//=p
    return n
if __name__=='__main__':
    vec=sorted(set(c[-1] for c in cases(3)))
    assert not [p for p in range(7,61,6) if all(p%j for j in range(2,p)) and pow(3,(p-1)//3,p)==1]
    left=[]
    used=Counter()
    effective=Counter()
    print('expressions of lengths zero through three, coefficient order rowwise, final entry H')
    for l,z in product(vec,(-1,0,1)):
        R=rep(l,z)
        m=sum(abs(x) for x in R)
        if m<=3:
            print(l,z,R)
            effective[l]+=1
        if m<6:continue
        g=0
        for s in range(2,21):
            g=strip(gcd(g,norm(witness(s,R))))
            if g==1:break
        used[m,s]+=1
        if g!=1:left.append((l,z,R,g))
    print('left',len(left))
    for r in left:print(r)
    print('counts by (length, last integer sample)', sorted(used.items()))
    assert sum(used.values())==85 and not left
    more=sorted(l for l,n in effective.items() if n>=2)
    print("possible multiple eigenspaces",more)
    assert more==[(0,0,0,0),(1,1,-1,-1),(1,1,-1,0),(1,1,0,-1),(1,1,0,0)]
