"""A necessary central character condition in a tame two-prime H_3 extension."""

from functools import lru_cache
from itertools import combinations
from norm import admissible_primes


@lru_cache(None)
def generator(p):
    # The image of this g generates the order-three quotient.
    for g in range(2,p):
        if pow(g,(p-1)//3,p) != 1:
            return g
    raise ValueError(p)


def log3(x,p):
    if p == 9:
        return (1, 2, 4, 8, 7, 5).index(x % 9) % 3
    t = (p-1)//3
    z = pow(x,t,p)
    r = pow(generator(p),t,p)
    return (1,r,r*r % p).index(z)


@lru_cache(None)
def norms(p):
    # A[0] is prod_(h in cubes mod p)(1-x^h), in Z[x]/(x^p-1).
    # A[i] evaluates at theta^(g^-i) at a primitive pth root theta.
    cubes = sorted({pow(j,3,p) for j in range(1,p)})
    A = [1]+[0]*(p-1)
    for j in cubes:
        A = [a-b for a,b in zip(A,A[-j:]+A[:-j])]
    g = generator(p)
    def conjugate(V):
        return [V[k*g % p] for k in range(p)]
    B = conjugate(A)
    C = conjugate(B)
    assert conjugate(C) == A
    # Galois-invariant cyclic sums evaluated at a primitive root.
    # First compute AB and A^2. The cubic traces need only coefficients 0 and 1.
    def multiply(V,W):
        ret = [0]*p
        for i,v in enumerate(V):
            if v:
                ret = [a+v*b for a,b in zip(ret,W[-i:]+W[:-i])]
        return ret
    def trace(V):
        return 3*V[0]-V[1]-V[g]-V[g*g % p]
    S1 = trace(A)
    S2 = trace(multiply(A,B))
    A2 = multiply(A,A)
    def dot(k):
        return sum(a*B[(k-j)%p] for j,a in enumerate(A2))
    cyc = 3*dot(0)-dot(1)-dot(g)-dot(g*g % p)
    return S1,S2,cyc


def weighted_log(p,q):
    # q is a cube mod p and p a cube mod q.
    assert log3(q,p)==log3(p,q)==0
    S1,S2,cyc = norms(p)
    R = [x for x in range(1,q) if (((x-S1)*x+S2)*x-p)%q==0]
    if len(R)<3:
        assert R and len(set(log3(x,q) for x in R))==1
        return 0
    a,b,c=R
    if (a*a*b+b*b*c+c*c*a-cyc)%q:
        b,c=c,b
    assert (a*a*b+b*b*c+c*c*a-cyc)%q==0
    assert (a*b*c-p)%q==0
    return (log3(b,q)+2*log3(c,q))%3


def possible(p,q):
    A=weighted_log(p,q)
    B=weighted_log(q,p)
    ok = [e for e in range(3) if (e*log3(p,9)-A)%3==0 and
                                 (e*log3(q,9)+B)%3==0]
    return (p*q,p,q,A,B,ok)


def test(exponent,maximum):
    lower=(3**exponent+3)//4
    primes=list(admissible_primes(maximum//lower,exponent))
    pairs=sorted((p*q,p,q) for p,q in combinations(primes,2)
                 if p*q<=maximum and log3(p,q)==log3(q,p)==0)
    for prod,p,q in pairs:
        T=possible(p,q)
        print(T,flush=True)
        if T[-1]:
            break


if __name__=='__main__':
    for k,m in ((5,50000),(7,1500000)):
        print("3^%d:" % k)
        test(k,m)
