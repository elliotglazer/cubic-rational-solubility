"""Residual bisection test in paper/signedbidegree.tex.

All arithmetic takes place in F_13[v], in ascending coefficient order.
This script runs with the Python standard library.
"""

from itertools import product

p = 13

def tr(A):
    while A and A[-1]%p==0:A.pop()
    return A
def mul(A,B):
    C=[0]*(len(A)+len(B)-1)
    for i,a in enumerate(A):
        if a:
            for j,b in enumerate(B): C[i+j]+=a*b
    return tr([a%p for a in C])
def add(A,B):
    C=A.copy()+[0]*max(len(B)-len(A),0)
    for i,b in enumerate(B):C[i]=(C[i]+b)%p
    return tr(C)
def scale(A,t):return tr([(a*t)%p for a in A])
def sub(A,B):return add(A,scale(B,-1))
def divm(A,B):
    u=pow(B[-1],-1,p)
    A=A.copy()
    C=[0]*(len(A)+1-len(B))
    while len(A)>=len(B):
        k=len(A)-len(B)
        t=A[-1]*u%p;C[k]=t
        for i,b in enumerate(B):A[k+i]=(A[k+i]-b*t)%p
        tr(A)
    return tr(C),A

def gcd(A,B):
    while B:
        A,B=B,divm(A,B)[1]
    return scale(A,pow(A[-1],-1,p))
def div(A,B):
    q,r=divm(A,B)
    assert not r
    return q
def degodd(A):
    # Extract factors whose multiplicities are prime to p, including
    # those greater than p, then recurse on the remaining p-th power.
    if len(A)<=1:return 0
    g=gcd(A,tr([(i*a)%p for i,a in enumerate(A)][1:]))
    H=div(A,g)
    d=0;sign=1
    while len(H)>1:
        d+=sign*(len(H)-1)
        sign=-sign
        A=div(A,H)
        H=gcd(A,H)
    assert all(not c or i%p==0 for i,c in enumerate(A))
    return d+degodd(A[::p])

def odd(A):
    if len(A)<6:return degodd(A)
    g=gcd(A,tr([(i*a)%p for i,a in enumerate(A)][1:]))
    # The odd-factor degree is at least deg(A) - 2 deg(g).
    if 2*len(g)+3<len(A):return 6
    return degodd(A)

def cases():
    out=set()
    L=range(p)
    R=[1,0,3];B=[-3%p,0,18%p]
    R3=scale(mul(mul(R,R),R),4)
    def cub(A):return mul(mul(A,A),A)
    def check(A,C):
        if len(gcd(A,C))>1:return
        A3=cub(A); C3=cub(C);F=add(A3,mul(B,C3))
        D=mul(A,sub(mul(A3,mul(F,F)),mul(R3,cub(C3))))
        d=odd(D)
        if d<=4:out.add((tuple(A),tuple(C),d))
    # First all quadratics over linear polynomials.
    for i in [0,1]:
        for a in product(L,repeat=i):
            C=list(a)+[1]
            for b in product(L,repeat=3):
                A=tr(list(b))
                if A:check(A,C)
    # Then R times linear over quadratic, avoiding duplicates.
    for a in product(L,repeat=2):
        C=list(a)+[1]
        for b in product(L,repeat=2):
            A=mul(R,tr(list(b)))
            if A:check(A,C)
    for i in [0,1]:
        for a in product(L,repeat=i):
            C=list(a)+[1]
            for b in product(L,repeat=2):
                if b[1]:check(mul(R,list(b)),C)

    return out

if __name__ == "__main__":
    out=cases()
    expected={((a,),(1,),0) for a in [1,3,9]}
    expected|={((a,a*l%13),(1,),0) for a in [1,3,9] for l in [6,7]}
    print(sorted(out))
    assert out==expected

