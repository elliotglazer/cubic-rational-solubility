# Traces of the two auxiliary genus-three curves w^3=P f(P)^j.
from itertools import product
def count(p,n):
    c=next(a for a in range(2,p) if pow(a,(p-1)//3,p)!=1 and pow(a,(p-1)//2,p)!=1)
    V=list(product(range(p),repeat=n));Z=V[0];I=(1,)+(0,)*(n-1)
    def mul(a,b):
        u=[0]*n
        for i,x in enumerate(a):
            for j,y in enumerate(b):
                u[(i+j)%n]+=x*y*(c if i+j>=n else 1)
        return tuple(x%p for x in u)
    def add(*args):
        return tuple(sum(x)%p for x in zip(*args))
    def scale(a,d):
        return tuple(x*d%p for x in a)
    cubes={mul(mul(a,a),a) for a in V[1:]}
    def norm(a):return 1 if a==Z else 3 if a in cubes else 0
    # f=(1+P+P^2)(1+P)/3 modulo cubes
    N=[1,1,1,1,1]
    for P in V:
        H=mul(add(I,P,mul(P,P)),add(I,P))
        H=scale(H,pow(3,-1,p))
        X=mul(P,H)
        N[0]+=norm(X)
        N[1]+=norm(mul(X,H))
        N[2]+=norm(mul(P,add(P,I)))
        # q f(P)= (P^2+P+1)/(3P)
        H0=scale(add(I,P,mul(P,P)),pow(3,-1,p))
        Q1=mul(H0,mul(P,P))
        N[3]+=norm(Q1)
        N[4]+=norm(mul(Q1,H))
    return N
def poly(p,t):
    a,b,c=t
    return [1,-a,(a*a-b)//2,(-a*a*a+3*a*b-2*c)//6,p*(a*a-b)//2,-p*p*a,p**3]
def remainder(P,E):
    r=P[:]
    for i in range(len(P)-len(E)+1):
        for j,z in reversed(list(enumerate(E))):
            r[i+j]-=r[i]*z
    return r[-2:]

def verify():
    p=7
    N=[count(p,n) for n in range(1,4)]
    assert N==[[5,5,9,7,5],[29,29,63,37,29],[392,392,324,304,392]]
    from math import comb
    for j in (0,1,3,4):
        t=[p**(i+1)+1-N[i][j] for i in range(3)]
        L=poly(p,t)
        if j==3:
            L=L[:3]+[-p*t[0],p*p]
            assert L==[1,-1,-6,-7,49]
        else:
            assert L==[1,-3,-6,43,-42,-147,343]
        d=len(L)-1
        S=[sum(L[d-i]*comb(i,b) for i in range(b,d+1)) for b in range(d+1)]
        assert all(x%3**((d-b+1)//2)==0 for b,x in enumerate(S))
        assert S[0]%3**(d//2+1)!=0
        print(j,N[0][j],N[1][j],N[2][j],L,S)
if __name__=='__main__':
    verify()
