"""Verify the shifted cross-ratio and triangular descent identities exactly."""
from itertools import product,combinations
from collections import Counter

count=Counter()
for p,w in ((13,3),(19,7),(31,5),(37,10)):
    assert pow(w,3,p)==1 and w!=1
    mu=[pow(w,i,p) for i in range(3)]
    log={a:i for i,a in enumerate(mu)}
    def cl(x):return log[pow(x%p,(p-1)//3,p)]
    Z=cl(w)
    for A in ((1,2,3,4),(1,3,4,5),(2,4,5,6),(1,2,4,7)):
        T=[x**3%p for x in A]
        if len(set(T))!=4:continue
        E=list(combinations(range(4),2))
        L={(i,j):cl(T[i]-T[j]) for i,j in E}
        phi={(i,j):cl(A[i]-w*A[j])-cl(A[i]-w*w*A[j])-Z for i,j in E}
        f=[sum(phi[i,j] for j in range(i+1,4))-sum(phi[j,i] for j in range(i))
           for i in range(4)]
        c0=sum(cl(A[i]-A[j]) for i,j in E)
        for k in product(range(3),repeat=4):
            x=[mu[y]*z%p for y,z in zip(k,A)]
            value=sum(cl(x[i]-x[j]) for i,j in E)
            shift=sum(k[i]*f[i] for i in range(4))
            quad=sum((k[i]-k[j])**2*L[i,j] for i,j in E)
            assert (value-c0-shift+quad)%3==0
            count['phase quadruples']+=1
        for i,j in E:
            D=T[i]-T[j]
            C=(w-w*w)**3*D*pow(2,-1,p)
            Y=9*D*(A[i]+A[j])*pow(2*(A[i]-A[j]),-1,p)
            assert (cl(Y+C)-phi[i,j])%3==0
            count['pair classes']+=1
        for i,j,k in combinations(range(4),3):
            B=[(A[i]-mu[l]*A[k])*(A[j]-mu[-l]*A[k])*(A[i]-mu[-l]*A[j])
               for l in range(3)]
            ell=L[i,k]+L[j,k]+L[i,j]
            assert sum(mu[-l]*B[l] for l in range(3))%p==0
            assert (cl(mu[-1]*B[1])-cl(B[0])+ell-phi[i,j]-phi[j,k]+phi[i,k])%3==0
            count['triangle classes']+=1

for p,a,b in product(range(3),repeat=3):
    for split in (False,True):
        if split:
            q=-p
            edges=(q-a,-q,q,q,-q,q+a)
            e=(1,-1,1,-1)
        else:
            q=p
            edges=(-q,q-a,q-a,q+a,q+a,-q)
            e=(1,1,-1,-1)
        for k in product(range(3),repeat=4):
            u=sum(k[i]*e[i] for i in range(4))
            v=k[2]-k[3]-k[0]+k[1] if split else k[0]-k[1]
            L=sum(z*(k[i]-k[j])**2 for z,(i,j) in zip(edges,combinations(range(4),2)))
            assert (L-q*u*u-a*u*v)%3==0
            count['quadratic identities']+=1
print(count)
