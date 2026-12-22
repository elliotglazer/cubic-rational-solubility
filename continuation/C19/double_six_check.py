"""Fermat cubics: recover the 72 signed quadrics by interpolation on six skew lines."""
from itertools import combinations, combinations_with_replacement, product
from strict_check import L, inter
from conductor_checks import det


def dot(v,w,p):
    return sum(a*b for a,b in zip(v,w)) % p


def plus(x,y,p):
    return tuple((a+b) % p for a,b in zip(x,y))


def scale(x,s,p):
    return tuple(a*s % p for a in x)


def basis(i):
    return tuple(int(i == j) for j in range(4))


def line_basis(line, zeta, p):
    return tuple(plus(basis(j), scale(basis(i), -pow(zeta, a, p), p), p)
                 for i,j,a in line)


def h(x,p):
    a,b,c,d = x
    return 324*a*b*c*d % p


def restriction(y,u,p):
    # Choose U on line, R transverse with l_y(R)=1, V complementary tangent.
    ell = tuple(3*t*t % p for t in y)
    assert dot(ell,u,p) == 0
    j = next(i for i in range(4) if ell[i])
    r = scale(basis(j),pow(ell[j],-1,p),p)
    for i in range(4):
        v = plus(basis(i),scale(r,-ell[i],p),p)
        d = det([y,u,v,r]) % p
        if d:
            b = 6*sum(a*b*c for a,b,c in zip(y,u,v))
            q = b*pow(d,-1,p) % p
            assert q*q % p == h(y,p)
            return q
    raise ArithmeticError("missing direction frame")


def mono(y,p):
    return tuple(a*b % p for a,b in combinations_with_replacement(y,2))


def solve(eqs,p):
    pivots = {}
    for row in eqs:
        for j in sorted(pivots):
            row = plus(row,scale(pivots[j], -row[j], p),p)
        j = next((k for k,v in enumerate(row) if v),None)
        if j is None:
            continue
        assert j < 10
        row = scale(row,pow(row[j],-1,p),p)
        for k,old in pivots.items():
            pivots[k] = plus(old,scale(row,-old[j],p),p)
        pivots[j] = row
    assert len(pivots) == 10
    return tuple(pivots[i][-1] for i in range(10))


def main(p):
    zeta = next(x for x in range(2,p) if pow(x,3,p) == 1)
    lines = [line_basis(M,zeta,p) for M in L]
    samples, raw = [], []
    for a,b in lines:
        pts = [(a,b), (b,a)] + [(plus(a,scale(b,j,p),p),b) for j in range(1,p)]
        raw.append([(mono(y,p), h(y,p)) for y,u in pts])
        samples.append([mono(y,p)+(restriction(y,u,p),) for y,u in pts])
    sixers = [s for s in combinations(range(27),6)
              if not any(inter[i][j] for i,j in combinations(s,2))]
    assert len(sixers) == 72
    quadrics, schur = {}, 0
    for s in sixers:
        t = tuple(j for j in range(27) if sum(inter[i][j] for i in s) == 5)
        assert t in sixers
        q = solve([row for i in s for row in samples[i][:3]],p)
        assert all(dot(row[:10],q,p) == row[-1] for i in s for row in samples[i])
        assert all((dot(row[:10],q,p)+row[-1]) % p == 0 for i in t for row in samples[i])
        assert all((i in s+t) == all((dot(m,q,p)**2-x) % p == 0 for m,x in rs)
                   for i,rs in enumerate(raw))
        if t in quadrics:
            assert q == scale(quadrics[t],-1,p)
        quadrics[s] = q
        def mixed(a,b):
            return (dot(mono(plus(a,b,p),p),q,p)-dot(mono(a,p),q,p)
                    -dot(mono(b,p),q,p)) % p
        if all(not mixed(a,b) for i in s for j in t if not inter[i][j]
               for a,b in product(lines[i],lines[j])):
            schur += 1
    assert len(set(quadrics.values())) == 72
    print(p, "signed quadrics",len(quadrics),"Schur polarity",schur,
          "quartic line tests",len(sixers)*27*(p+1))


if __name__ == "__main__":
    for p in [7,13,19,31]:
        main(p)
