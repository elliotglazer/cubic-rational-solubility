"""Finite paired examples in result.md. Uses integer numerators modulo q."""
from itertools import product


def diagonal(a, vector, q):
    return tuple((x * y) % q for x, y in zip(a, vector))


def determinant_sum(x, y, q):
    return sum(a*d - b*c for (a,b), (c,d) in zip(x, y)) % q


def verify(m):
    q = 3 ** m
    t = q // 3
    zero = (0,0)
    d, s = (0,t), (t,0)
    identity = (1,0), (0,1)
    # Signs encoded by 0=minus, 1=plus.
    def scalar(c, x):
        return diagonal((c,c), x, q)
    def le(sign, x):
        return diagonal(((1,3), (-3,-1))[sign], x, q)
    def lh(sign, x):
        return le(1-sign,x[0]), le(sign,x[1])
    def w(sign, x):
        return le(sign,x), zero
    def b(x):
        return zero, diagonal((1,3),x,q)
    def wa(sign, x):
        return scalar(-1,le(1-sign,x[0]))
    def ba(x):
        return diagonal((3,1),x[1],q)
    def add(x, y):
        return tuple(tuple((a+b)%q for a,b in zip(v,w)) for v,w in zip(x,y))
    def scale_h(c, x):
        return scalar(c,x[0]), scalar(c,x[1])
    basis = [(v,zero) for v in identity]+[(zero,v) for v in identity]
    for i in (0,1):
        for u in identity:
            assert le(1-i,le(i,u)) == scalar(-3,u)
            assert wa(i,w(i,u)) == ba(b(u)) == scalar(3,u)
            assert wa(i,b(u)) == ba(w(i,u)) == zero
            assert w(1-i,le(i,u)) == lh(i,w(i,u))
            assert b(le(i,u)) == lh(i,b(u))
            for v in basis:
                assert determinant_sum(w(i,u),v,q) == determinant_sum((u,),(wa(i,v),),q)
                assert determinant_sum(b(u),v,q) == determinant_sum((u,),(ba(v),),q)
        for u in basis:
            assert add(w(i,wa(i,u)),b(ba(u))) == scale_h(3,u)
            assert lh(1-i,lh(i,u)) == scale_h(-3,u)
            for v in basis:
                assert (determinant_sum(lh(i,u),v,q)+determinant_sum(u,lh(1-i,v),q))%q==0
    eta = s,d
    assert ba(eta) == d and wa(0,eta) == zero
    assert w(0,d) == w(1,s) == b(d) == (zero,zero)
    x2 = s, scalar(-1,d)
    top = scale_h((-1)**(m-1),((1,0),(0,-1)))
    assert scale_h((-3)**(m-1),top) == x2 and lh(1,x2) == eta
    assert scale_h((-3)**m,top) == (zero,zero)
    for a,c in product(range(3),repeat=2):
        # H^+ first kernel consists of d in first slot and s in second.
        y = add(x2,(scalar(a,d),scalar(c,s)))
        assert lh(1,y)==eta and wa(1,y) == scalar(-1,s)
    term1 = w(1,ba(x2))
    term2 = b(wa(1,x2))
    assert term1 == (d,zero) and term2 == (zero,scalar(-1,s))
    values = tuple(determinant_sum(top,term,q) for term in (term1,term2))
    assert min(values)>0 and sum(values) == q
    print("m =",m,"length =",2*m,"terminal numerators =",values,"mod",q)


if __name__ == "__main__":
    for m in (2,3,4,5,10,24):
        verify(m)
