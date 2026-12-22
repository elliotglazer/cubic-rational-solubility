"""Finite identities of norm.md, independent of number-field realization."""
from itertools import product
F=range(3)

# In Z[zeta], multiplication by zeta on the coordinates of 1,zeta.
def zeta(t):
    a,b=t
    return (-b,a-b)
def rot(t,n):
    for _ in range(n%3): t=zeta(t)
    return t

def divlam(t):
    a,b=t
    assert (a-2*b)%3==(2*a-b)%3==0
    return ((-a+2*b)//3,(-2*a+b)//3)

def term(i):
    a,b=rot((1,0),i)
    return divlam((a-1,b))

def mrow(v):
    # For integral coordinates of O_d^3, lambda_d e_i agrees with z.
    return tuple((a+b)%3 for a,b in v)+(-sum(b for a,b in v)%3,)

def lattices():
    for alpha,beta in product(F,repeat=2):
        v=(alpha-beta,-alpha-beta,-beta)
        t=term(-beta)
        assert mrow(((0,0),(0,0),t))==(0,0,beta,-beta*beta%3)
        first,second=term(v[0]),term(v[1])
        row=mrow((first,tuple(-x for x in second),(0,0)))
        assert row==((-alpha+beta)%3,(-alpha-beta)%3,0,alpha*beta%3)
    # H^1(A,R) represented by numerator vectors modulo diag(1,1,1).
    mod=lambda x: tuple((t-x[0])%3 for t in x)
    R={mod(x) for x in product(F,repeat=3)}
    P={x for x in R if sum(x)%3==0}
    assert len(R)==9 and len(P)==3 and (0,0,1) not in P
    print("rotation lift and integral cosets verified")

def symbols():
    for c in product(F,repeat=3):
        R=[(c[i]-c[(i+1)%3])%3 for i in F]
        assert sum(R)%3==0
        assert all((sum(c)-sum(i*R[(i+j)%3] for i in F))%3==0 for j in F)
    for p,q,r,s in product(F,repeat=4):
        assert (q*r-(p*q+r*s-(p+r)*(q+s))-(p*s-q*r))%3==0
    for u,v,j,l in product(F,repeat=4):
        cup=lambda x,y:(x[0]*y[1]-x[1]*y[0])%3
        A=(0,1); B=(u,v)
        K=(0,2*l)
        assert cup(K,(j*u,j*v))==(l*j*cup(B,A))%3
    print("weighted norm, alternating primitive and nonsplit signs verified")

if __name__=="__main__":
    lattices()
    symbols()
