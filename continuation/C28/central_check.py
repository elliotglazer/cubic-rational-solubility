"""Second computation of §18 using Euler's criterion in the period algebra."""
from central import generator, log3, weighted_log
from itertools import product


def direct(p,q):
    assert log3(p,q)==log3(q,p)==log3(3,p)==log3(3,q)==0
    g=generator(p)
    cosets = [[x for x in range(1,p) if log3(x,p)==j] for j in range(3)]
    # Evaluate on 0 plus three representatives of the cosets.
    reps=[0,1,g,g*g%p]
    # Coordinates in the basis consisting of sums on each of the three cosets.
    # Constant 1 has coefficients (-1,-1,-1).
    def expand(V):
        v=[c%q for c in V]
        return tuple((c-v[0])%q for c in v[1:])
    def basis(i,j):
        S=set(cosets[j])
        return expand(sum((k-x)%p in S for x in cosets[i]) for k in reps)
    indices=tuple(product(range(3),repeat=2))
    tab={(i,j):basis(i,j) for i,j in indices}
    def mul(A,B):
        return tuple(sum(A[i]*B[j]*tab[i,j][k] for i,j in indices)%q
                     for k in range(3))
    def power(A,n):
        if not n:
            return (q-1,)*3
        v=power(mul(A,A),n//2)
        return mul(A,v) if n%2 else v
    def period(i):
        V=[1]+[0]*(p-1)
        for a in cosets[i]:
            V=[(z-V[(k-a)%p])%q for k,z in enumerate(V)]
        return expand(V[k] for k in reps)
    A,B,C = map(period,(0,2,1))
    assert mul(A,mul(B,C))==((-p)%q,)*3
    W=power(mul(B,mul(C,C)),(q-1)//3)
    assert len(set(W))==1
    return next(n for n in range(3) if (W[0]+pow(generator(q),n*((q-1)//3),q))%q==0)


if __name__=='__main__':
    for p,q in ((73,103),(547,619),(577,619),(577,757),(547,1303),(967,1009),(577,2251)):
        A,B=direct(p,q),direct(q,p)
        assert A==weighted_log(p,q) and B==weighted_log(q,p)
        print(p,q,A,B,"OK")
