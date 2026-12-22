"""Split residue checks for the sign and tensor identities, not global arithmetic."""
from itertools import product
from math import prod
from random import Random


def rank_mod(v,p):
    pivots={}
    for vec in v:
        a=list(t%p for t in vec)
        for j in range(len(a)):
            if not a[j]:
                continue
            if j in pivots:
                a=[(b-a[j]*c)%p for b,c in zip(a,pivots[j])]
            else:
                pivots[j]=[(x*pow(a[j],-1,p))%p for x in a]
                break
    return len(pivots)


def tests(p):
    rng=Random(p)
    root={}
    for i in range(1,p):
        root[i**3%p]=i
    zeta=root[1]
    assert zeta!=1
    z=(1,zeta,zeta**2%p)
    def div(x,y):
        return x*pow(y%p,-1,p)%p
    total=0
    for s in range(3,p-1):
        H=div((2*s-1)*(2-s),8*s)
        D=(9-8*H)%p
        R=H*D%p
        if not all(e in root for e in (H,D,(2*s-1)%p)):
            continue
        u,v,h=root[(2*s-1)%p],root[D],root[H]
        gamma=[h*(s+1)*u*e%p for e in z]
        t=[(a+div(R,a))%p for a in gamma]
        r=[(h**2*v*e+h*(v*e)**2)%p for e in z]
        b=[(h*v*e+h**2*(v*e)**2)%p for e in z]
        if len(set(t+r+b))<9:continue
        z0=[div((u*e+div(2*h,u*e))**2,h) for e in z]
        y0=[div((v*e+2*h)**2,h*v*e) for e in z]
        assert (prod(z0)*H-(D-6)**2)%p==0
        assert (prod(y0)*H*D-81)%p==0
        assert all((x**3-3*R*x-R*(R+1))%p==0 for x in b)
        for j,k in product(range(3),repeat=2):
            lam=z[k-j]
            assert (r[j]-b[k]-h*v*z[j]*(h-lam)*(1-lam**2*v*z[j]))%p==0
        cross=[div(r[j]-b[0],r[j]-b[1]) for j in range(3)]
        assert div(cross[1],cross[0])==div(1-zeta**2*v,2*(h-1))**3%p
        assert div(cross[2],cross[1])==div(1-zeta*v,2*(h-zeta**2))**3%p
        tensor={}
        for k in range(3):
            rows=[div(zz*(x-b[k]),3*(x*x-R)) for x,zz in zip(t,z0)]
            cols=[div(yy*(x-b[k]),3*(x*x-R)) for x,yy in zip(r,y0)]
            assert (prod(rows)-prod(cols))%p==0
            A=[[rng.randint(1,p-1) for j in range(3)] for i in range(3)]
            for i in range(2):A[i][2]=div(rows[i],A[i][0]*A[i][1])
            for j in range(3):A[2][j]=div(cols[j],A[0][j]*A[1][j])
            assert prod(A[2])%p==rows[2]
            for i,j in product(range(3),repeat=2):
                tensor[(i+j)%3,(i-j)%3,k]=A[i][j]
        variants=[lambda i,j,k:tensor[i,j,k],lambda i,j,k:tensor[j,k,i],lambda i,j,k:tensor[k,i,j]]
        for d in variants:
            mat=[[prod(d(i,(s*i+b)%3,k) for i in range(3))%p for s,b in product((1,-1),range(3))]
                 for k in range(3)]
            assert rank_mod(mat,p)==2
            assert all(rank_mod([[row[a],row[b]] for row in mat],p)==2 for a in range(3) for b in range(3,6))
        total+=1
    return total


if __name__=="__main__":
    primes=[next(p for p in range(a,a+200) if p%3==1 and all(p%d for d in range(2,1+int(p**0.5)))) for a in range(1000,10001,1000)]
    print("primes",primes)
    cases=sum(tests(p) for p in primes)
    print(cases,"sets of norm factors and cross ratios")
    print(3*cases,"rank-two determinant tests")
    print(27*cases,"opposite-column nonproportionality tests")
