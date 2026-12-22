"""Formal tests of generic.md using vectors of formal cube classes."""
from itertools import product
from stein import a,p,C,S,D,E,e,add,sub,mul,mom,rel

def sum0(V):
    return mom(V,0)

def first(D,E,C,S):
    d,ee,c,s=map(sum0,(D,E,C,S))
    return add(d,ee,c),sub(ee,d),add(d,ee,s)

def second(D,E,C,S):
    d,ee,c,s=(mom(v,1) for v in (D,E,C,S))
    return add(d,ee,c),sub(add(ee,s),add(d,a))

def third(D,E,C,S):
    return sub(e("3"),add(*(mom(v,2) for v in (D,E,C,S))))

def shift(V,k,b):
    return [add(V[(i+k)%3],b) for i in range(3)]

def check():
    ee,ef,ff=first(D,E,C,S)
    x=(1,1,-1,-1)
    f=(1,-1,1,-1)
    g=(1,-1,-1,1)
    r=sub(sum0(S),sum0(C))
    x14=sub(sum0(E),sum0(C))
    x23=sub(sum0(D),sum0(C))
    edges=((0,2,r),(0,3,x14),(1,2,x23),(1,3,r))
    def lap(v,w):
        return sub(add(*(mul((v[i]-v[j])*(w[i]-w[j]),c) for i,j,c in edges)),
                   mul(2*sum(h*k for h,k in zip(v,w)),r))
    assert (lap(x,x),lap(x,f),lap(f,f))==(ee,ef,ff)
    assert not any(lap(g,w) for w in (x,f,g))
    assert ff==rel
    b,be=second(D,E,C,S)
    psi=third(D,E,C,S)
    for i,j in product(range(3),repeat=2):
        args=(shift(D,j-i,mul(i,a)),shift(E,-i-j,mul(i+j,a)),
              shift(C,-i,mul(i,a)),shift(S,-j,mul(j,a)))
        assert first(*args)==(ee,ef,ff)
        assert second(*args)==(add(b,mul(i,ee),mul(j,ef)),
                               add(be,mul(i,ef),mul(j,ff)))
        assert third(*args)==add(psi,mul(i,b),mul(j,be),mul(-i*i,ee),
                                  mul(-2*i*j,ef),mul(-j*j,ff))
    # Special arc at s=u=-1.  [ζ−1]=[λ]-a, [ζ²−1]=[λ]+a, [3]=2[λ].
    l=mul(2,e("3"))
    arcs=([add(e("t"),e(x)),sub(l,a),add(l,a)] for x in ("1-r","1+r","unit","r"))
    args=list(arcs)
    assert not any(second(*args)) and not third(*args)
    A=[sub(add(D[i],E[i],C[i]),add(p,sum0(C))) for i in range(3)]
    assert sub(A[1],A[2])==b
    assert sub(add(*A),rel)==mul(-1,r)
    simple=add(e("3"),p,S[0],A[0])
    assert sub(simple,psi)==rel
    print("Verified normalized first block, 9 deck shifts, special arc and rational A_i formulas.")

if __name__=="__main__":
    check()
