"""Exact finite-field checks for C17/picard.md. No dependencies."""
from itertools import product

def check(q):
    assert q % 3 == 1
    def inv(a):
        return pow(a % q, -1, q)
    def cbr(a):
        assert a % q
        return pow(a, (q-1)//3, q) == 1
    def roots(p,r):
        values = [(p*x**3+x+r) % q for x in range(q)]
        return [x for x,y in enumerate(values) if not y]
    rt = next(a for a in range(q) if (a*a+3) % q == 0)
    seen = set()
    n = 0
    cardano = 0
    axis = 0
    for x, y in product(range(2,q), repeat=2):
        s = (x+y-1) % q
        if not s or x==y:
            continue
        n += 1
        v = -x*y*inv(s*s) % q
        v1 = -(x-1)*(y-1)*inv(s*s) % q
        u, u1 = ((v+j*(v1-v)) % q for j in (x,y))
        L = -x*y*(x-1)*(y-1)*inv(s**4) % q
        r = (x*(x-1)+y*(y-1))*inv(s*s) % q
        p = inv(27*L)
        seen.add((p,r))
        assert len(set([u,u1,v,v1])) == 4
        assert (u+u1-r) % q == (v+v1-r+1) % q == 0
        assert (u*u1+L) % q == (v*v1+L) % q == 0
        assert (u-v)*inv(v1-v) % q == x
        assert (u1-v)*inv(v1-v) % q == y
        d = 3*rt*p*(u-u1) % q
        H = lambda a: (-4*p-27*p*p*a*a) % q
        assert d*d % q == H(r)
        rj = (r + H(r)*inv(27*p*p)) % q
        assert H(rj) == -H(r)*H(r-1)*inv(27*p*p) % q
        B, C = x*inv(y) % q, (x-1)*inv(y-1) % q
        assert B*C % q == u*inv(u1) % q
        for name,a,z in [('H',r,B*C),('J',rj,B*inv(C)),('G',r-1,v*inv(v1))]:
            assert len(roots(p,a)) == (3 if cbr(z) else 0), (q,x,y,name)
        for d0 in range(1,q):
            if (d0*d0+L) % q:
                continue
            cardano += 1
            a = u*inv(d0) % q
            b = v*inv(d0) % q
            c = (b-a)*inv(a*b-1) % q
            assert (a+inv(a))*d0 % q == r
            assert (b+inv(b))*d0 % q == (r-1) % q
            assert (c+inv(c))*d0 % q == rj
            assert B*C % q == a*a % q
            assert B*inv(C) % q == c*c % q
        for t in {1, 2, 3, q-1}:
            axis += 1
            A = p*inv(t) % q
            el = inv(t*d)
            lead = -inv(A*A*(u-u1)**4*u*u1) % q
            assert cbr(lead*inv(el))
            assert (-L)*(u-u1)*inv(t*d) % q == A*inv((3*rt*p)**3) % q
    assert n == (q-2)*(q-4)+1 == len(seen)*4
    return n,cardano,axis

if __name__ == '__main__':
    output = [check(q) for q in [7,13,19,31,37,43,61]]
    print("ordered parameters, Cardano identities, diagonal comparisons")
    print(*(sum(a) for a in zip(*output)))
