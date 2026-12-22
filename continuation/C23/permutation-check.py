"""Finite-field tests of the identities in permutation.md.
These tests do not establish local solubility, reciprocity or analytic inputs.
"""
from itertools import product


def check_prime(p):
    z = next(z for z in range(2, p) if pow(z,3,p)==1)
    lam = (z-z*z)%p
    def inv(t):
        return pow(t,-1,p)
    def add(P,Q):
        if P is None: return Q
        if Q is None: return P
        x,y=P
        a,b=Q
        if a==x and (y+b)%p==0: return None
        s=((3*x*x)*inv(2*y) if x==a else (y-b)*inv(x-a))%p
        c=(s*s-x-a)%p
        return c,(s*(x-c)-y)%p
    def mul(P):
        if P is None: return None
        x,y=P
        return add((x*z%p,y),(x*z*z%p,-y%p))
    count, aligned, orientations = 0,0,set()
    for b in range(1,p):
        T=(0,b)
        def F(P):
            x,y=P
            return (-(y-b*lam)*inv(y+b*lam))%p
        points=[(x,y) for x,y in product(range(p),repeat=2)
                if (y*y-x*x*x-b*b)%p==0]
        rootsT=[P for P in points if mul(P)==T]
        for R in points:
            Q=mul(R)
            if mul(Q) is None: continue
            x,y=R
            assert Q[0]==(-(x**3+4*b*b)*inv(3*x*x))%p
            for s in (1,-1):
                assert (Q[1]-s*b-pow((y+s*b*lam)*inv(lam*x),3,p))%p==0
            Qs=[Q,add(Q,T),add(Q,(0,-b%p))]
            u=[2*b*inv(P[0])%p for P in Qs]
            assert pow(F(R),3,p)==u[1]*inv(u[2])%p
            orientation=F(add(R,T))*inv(F(R))%p
            assert orientation in (z,z*z%p)
            orientations.add(orientation)
            count+=1
            if not rootsT: continue
            for R0 in rootsT:
                n=F(R)*u[2]*inv(F(add(R,R0)))%p
                assert pow(n,3,p)==u[0]*u[1]*u[2]%p
                assert F(add(R,(R0[0],-R0[1]%p)))==F(R)*n*inv(u[1])%p
                aligned+=1
    assert len(orientations)==1
    return count,aligned


def affine():
    count=0
    for A,chi,nu,B,H in product(range(3),(-1,1),(-1,1),range(3),range(3)):
        for w in product(range(3),repeat=3):
            s=sum(w)
            V=sum(i*x for i,x in enumerate(w))
            Y=A*s-V
            lhs=sum(x*(B-H*nu*(i-A)) for i,x in enumerate(w))
            assert (lhs-s*B-Y*nu*H)%3==0
            # Cochain (11) and a zero-cochain change using same tuple
            assert (-s*B+V*H+sum(x*(B-H*i) for i,x in enumerate(w)))%3==0
            dc=[chi*w[((i-A)*nu)%3]-w[i] for i in range(3)]
            assert (A*sum(dc)-sum(i*x for i,x in enumerate(dc))
                    +s*A+(chi*nu-1)*V)%3==0
            count+=1
    return count


if __name__=="__main__":
    results=[check_prime(p) for p in (7,13,19,31,37,43,61,67,73,79)]
    print("Elliptic radical and translation checks",sum(x for x,y in results))
    print("Kernel framing identifications",sum(y for x,y in results))
    print("Permutation and cochain identities",affine())
