"""Realize small instances of C27 §5 by elementary cubic-residue enumeration."""
from itertools import product
from math import isqrt
def phase(p,x):
    if p==3:
        return [1,2,4,8,7,5].index(x%9)%3
    assert p%3==1 and x%p
    z=1
    for g in range(2,p):
        z=pow(g,(p-1)//3,p)
        if z!=1:break
    return [1,z,z*z%p].index(pow(x,(p-1)//3,p))
def candidates():
    for p in range(7,500000,6):
        if all(p%j for j in range(5,isqrt(p)+1,2)):yield p
def dot(x,y):
    return sum(i*j for i,j in zip(x,y))%3
def transpose(X):
    return list(zip(*X))
def matrix(P,R,sign):
    return [[(R[i]*sign[j]*phase(pj,pi) if i!=j else
            -sum(R[k]*sign[i]*phase(pi,pk) for k,pk in enumerate(P) if i!=k))%3
            for j,pj in enumerate(P)] for i,pi in enumerate(P)]
def ker(M):
    return [x for x in product(range(3),repeat=len(M)) if not any(dot(v,x) for v in M)]
def demo(I,alpha,R):
    n=len(I); M=matrix(I,R,[1]*n)
    b=[dot(row,alpha)*a%3 for row,a in zip(M,alpha)]
    assert not dot(b,alpha)
    xs=[[(int(i==j)-int(i==n-1)*alpha[j]*alpha[-1])%3
          for i in range(n)] for j in range(n-1)]
    xs.append([(b[i]-sum(x[i] for x in xs))%3 for i in range(n)])
    hyper=[z for z in product(range(3),repeat=n) if sum(z)%3==1]
    for zs in product(hyper,repeat=n):
        S=[[(M[i][j]-int(i==j)*b[i]+sum(z[i]*x[j] for z,x in zip(zs,xs)))%3
              for j in range(n)] for i in range(n)]
        if len(ker(S))==3:break
    else:raise AssertionError('no Schur complement')
    P=list(I); r=list(R); sign=[1]*n
    for j,(x,z) in enumerate(zip(xs,zs)):
        y=[v*w%3 for v,w in zip(z,R)]
        for p in candidates():
            if p in P:continue
            if 3 not in I and j+1==n and (phase(3,p)+sum(a*phase(3,i) for i,a in zip(P,r)))%3!=1: continue
            if any(phase(i,p)!=a for i,a in zip(I,x)):continue
            if any(phase(i,p) or phase(p,i) for i in P[n:]):continue
            for sg in (1,-1):
                if all((sg*phase(p,i)-w)%3==0 for i,w in zip(I,y)):break
            else:continue
            P.append(p);sign.append(sg);r.append(1)
            break
        else: raise AssertionError('prime bound')
    A=matrix(P,r,sign); K=ker(A)
    assert len(K)==3 and tuple(alpha+[0]*n) in K
    print('I',I,'alpha',alpha,'old valuations',R,'new primes',P[n:],'new signs',sign[n:],'kernel',K)
for args in [([7],[1],[1]),([19],[1],[2]),([7,13],[1,2],[2,1]),([3,7],[1,1],[2,1]),([3,13],[1,2],[2,2])]:
    demo(*args)
