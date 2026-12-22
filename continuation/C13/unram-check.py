"""Finite consistency tests for the integral coefficient in unram §3 and §5.
These test the pairing identity, not the geometric or field hypotheses.
"""
from itertools import product
from random import Random

rng = Random(23131222)
def elt(x):
    return x if isinstance(x, tuple) else (x % 9, 0)
def add(a,b):
    x,y=elt(a); z,w=elt(b)
    return (x+z)%9,(y+w)%9
def neg(a):
    x,y=elt(a)
    return (-x)%9,(-y)%9
def mul(a,b):
    x,y=elt(a); z,w=elt(b)
    return (x*z-3*y*w)%9,(x*w+y*z)%9
def conj(a):
    x,y=elt(a)
    return x,(-y)%9
def at2(a):
    x,y=elt(a)
    assert x%3==0 and y%3==0,(x,y)
    return (-x//3)%3
def divlam(a):
    x,y=elt(a)
    assert x%3==0,(x,y)
    return y,(-x//3)%9
def total(values):
    v=elt(0)
    for a in values:v=add(v,a)
    return v
def dot(a,b):return total(mul(x,y) for x,y in zip(a,b))
def mat(A,w):return [dot(r,w) for r in A]
def times(A,B):return [[dot(r,c) for c in zip(*B)] for r in A]
def plus(u,v):return [add(x,y) for x,y in zip(u,v)]
def minus(u,v):return [add(x,neg(y)) for x,y in zip(u,v)]
def scale(c,u):return [mul(c,x) for x in u]
def gram(u,v):return dot(mat(G,u),list(map(conj,v)))
def rv():return [rng.randrange(3) for _ in range(4)]
def rm():return [rv() for _ in range(4)]
L=(0,1)
def digits(*args):
    ans=elt(0)
    for a in reversed(args):ans=add(a,mul(L,ans))
    return ans
seen=0
for g,c,vc in product((1,-1),(1,-1),(0,-3,3)):
    G=[[1,0,0,0],[0,g,0,0],[0,0,0,c],[0,0,c,vc]]
    Gi=[[1,0,0,0],[0,g,0,0],[0,0,0,c],[0,0,c,0]]
    for a,b in product(range(3),repeat=2):
        if a==b==0:continue
        P=[0,b,-a,0]
        for _ in range(40):
            n,nu,rho,tau=rv()
            N=[[rho,-n*a,-n*b,0],[-g*n*a,0,0,0],
               [0,0,0,0],[-c*n*b,0,0,0]]
            temp=rm()
            S=[[temp[i][j]-temp[j][i] for j in range(4)] for i in range(4)]
            N2=times(N,N)
            M=[plus(x,scale(2,y)) for x,y in zip(times(Gi,S),N2)]
            Braw=rm()
            R=[[digits(int(i==j),N[i][j],M[i][j],Braw[i][j]) for j in range(4)]
                 for i in range(4)]
            chi=digits(1,tau,rng.randrange(3),rng.randrange(3))
            T=[divlam(x) for x in minus(scale(chi,mat(R,P)),P)]
            ts=scale(divlam(add(chi,-1)),P)
            X1,X2,X2s=rv(),rv(),rv()
            X1[3]=0
            Xs1=[0,X1[1],X1[2],0]
            X2s=[0,X2s[1],X2[2],0]
            X=[digits(nu*p,u,v) for p,u,v in zip(P,X1,X2)]
            Xs=[digits(nu*p,u,v) for p,u,v in zip(P,Xs1,X2s)]
            lhs=at2(add(gram(T,scale(chi,mat(R,X))),neg(gram(ts,scale(chi,Xs)))))
            # Read A and B only after the matrix product, retaining lambda^3 carries.
            pair=[divlam(divlam(x)) for x in minus(mat(R,P),P)]
            A=[x%3 for x,y in pair]; B=[y%3 for x,y in pair]
            assert gram(A,P)[0]%3==0
            eta=at2(gram(P,minus(X,Xs)))
            rhs=(tau*eta+gram(B,P)[0]*nu-gram(A,X1)[0])%3
            assert lhs==rhs,(lhs,rhs)
            seen+=1
print('Order-two Hermitian subtraction checks over O/9',seen)
seen=0
for M,negative,transposed in product(range(1,21),range(20),(True,False)):
    if M%3==0:continue
    l=3
    while l<2*negative+3+4*M:l*=3
    e=9
    for localE,localM in ((1,4),(0,0),(1,3)):
        if transposed and localM==3:continue
        n=4*M+e*l; q=(e+1)*l//2
        donor=2*e*l-2 if transposed else 4*q-2
        dE=1+4*M*localE+q-1-negative-(n+1)//2
        dM=2+4*M*localM+donor-2*negative-2*n-1
        assert dE>=1 and (dM-2*(dE-1))%2==1
        assert e*l-2>=l if transposed else True
        seen+=1
print('Signed degree and index schedules',seen)
