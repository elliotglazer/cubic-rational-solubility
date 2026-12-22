"""Finite checks of shared6.md in all eighteen ramified rational frames."""
from itertools import product
from cubic3 import F
from mwt import nz

# In E write θ³=2^e j.  Work with θ^6=-3·4^e mod θ^10.
def test(e,sigma,r):
    k=2**e
    c=k*k
    def carry(v,n=10):
        u=list(v[:n])+[0]*(n-len(v))
        for i in range(n):
            t=(u[i]+1)%3-1
            if i+6<n:
                u[i+6]-=(u[i]-t)//3*pow(c,-1,3**5)
            u[i]=t
        return tuple(u)
    def mult(x,y):
        return carry([sum(x[i]*y[n-i] for i in range(n+1)) for n in range(10)])
    def plus(x,y):return carry([a+b for a,b in zip(x,y)])
    def exp(x,j):
        u=carry([1])
        while j:
            if j%2:u=mult(u,x)
            x=mult(x,x);j//=2
        return u
    def inv(x):
        assert x[0]
        u=carry([x[0]])
        for _ in range(6):u=mult(u,plus(carry([2]),mult(mult(x,u),carry([-1]))))
        assert mult(x,u)==carry([1])
        return u
    j=carry([0,0,0,pow(k,-1,3**5)])
    zeta=mult(plus(j,carry([-1])),inv(carry([2])))
    beta=mult(plus(carry([1]),mult(carry([3]),j)),inv(plus(carry([1]),mult(carry([-3]),j))))
    d=exp(zeta,sigma%3)
    d=mult(d,exp(beta,r))
    eps=(sigma*k+1)%3-1
    v=mult(carry([1,-eps]),inv(carry([1,eps])))
    y=mult(d,exp(v,3))
    assert nz(plus(y,carry([-1])))==7
    M=carry([1,0,0,0,-pow(c,-1,3**5),-pow(c,-1,3**5)])
    assert M[4:6]==(-1,-1)
    pi=carry([0,0,-1])
    four=mult(carry([4]),inv(exp(plus(carry([1]),pi),3)))
    assert nz(plus(four,carry([-1])))==8
    # U=[9]=[4^(-2e)] and u=[9·4^e]=[4^(-e)].
    label=mult(M,exp(four,e))
    disc=plus(carry([1]),mult(carry([-4]),label))
    assert nz(disc)==4 and disc[4]==1
    assert label[4:6]==(-1,-1)
    print(e,sigma,r,'D0',y[7:],'label',label[4:],'disc',disc[4:])

if __name__=='__main__':
    for args in product(range(3),(1,-1),range(3)):test(*args)
    f=F((1,0,0));s=f.X()
    X=s[(0,f.un[f.one])]
    assert len(X)==9 and all((0,f.un[u]) in X for u in f.u if u[1]==0)
    print('Passed 18 profiles and the cubic scalar enumeration.')
