"""Negative-valuation branch of tritangent.md §3, with two unramified cubics."""
from itertools import product

def witness(p,c,b,e,q0,exponents,n=10):
    # F=Q_p(a), a^3=c. Write X=X0+X2*a^2, leaving X1=0.
    assert pow(c,(p-1)//3,p)!=1 and (p-1)%3==0
    i,j,k=exponents
    assert i+j+k==3*e
    def eval_at(U,mod):
        y=[p**i,p**j,p**k]
        slot=2 if k else 1
        y[slot]*=U
        x0=-sum(y)*pow(3,-1,mod)%mod
        x2=-sum(u*v for u,v in zip(y,b))*pow(3*c,-1,mod)%mod
        norm=x0**3+c*c*x2**3
        assert (3*x0+sum(y))%mod==0 and (3*c*x2+sum(u*v for u,v in zip(y,b)))%mod==0
        return (norm-q0*U)%mod
    U=0
    for s in range(n):
        mod=p**(s+1)
        U+=p**s*(eval_at(U,mod)//(p**s)*pow(q0,-1,p)%p)
        assert eval_at(U,mod)==0 and U%p
    return (i-j)%3

if __name__=='__main__':
    count=0
    for (p,c),b,e in product([(7,2),(13,2)],[(0,1,-1),(3,3,3),(0,1,1),(0,0,0)],range(1,4)):
        for q0 in range(1,p):
            targets={witness(p,c,b,e,q0,x)
                      for x in [(1,3*e-1,0),(2,3*e-2,0),(0,0,3*e)]}
            assert targets=={0,1,2}
            count+=1
    print('Negative Gale charts checked:',count,'at ten digits, all three evaluations each.')
