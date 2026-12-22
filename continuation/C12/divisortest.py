"""Finite-field verification of divisor.md (29)-(30). Standard library only."""
from collections import Counter
from itertools import product
from random import Random


class FF:
    """Store nonzero elements of F_p[t]/(t^d-b) by powers of a generator."""
    def __init__(self, p, d):
        self.p, self.d = p, d
        b = next(i for i in range(2, p) if pow(i, (p-1)//d, p) != 1) if d > 1 else 0
        self.elements = list(product(range(p), repeat=d))
        self.zero = self.elements[0]
        self.one = (1,) + (0,)*(d-1)
        self.n = p**d-1
        def multiply(x,y):
            v = [0]*d
            for i,a in enumerate(x):
                for j,c in enumerate(y):
                    v[(i+j)%d] += (1 if i+j<d else b)*a*c
            return tuple(i%p for i in v)
        for g in self.elements[1:]:
            current, log, exp = self.one, {}, []
            while current not in log:
                log[current] = len(exp)
                exp.append(current)
                current = multiply(current,g)
            if len(exp) == self.n:
                self.exp, self.log = exp, log
                return
        raise AssertionError("no generator")

    def mul(self,*xs):
        return self.zero if self.zero in xs else self.exp[sum(self.log[x] for x in xs)%self.n]

    def pow(self,x,n):
        if x == self.zero:
            assert n > 0
            return self.zero
        return self.exp[(self.log[x]*n)%self.n]

    def add(self,*xs):
        return tuple(sum(z)%self.p for z in zip(*xs))

    def scalar(self,i):
        return (i%self.p,) + (0,)*(self.d-1)

    def roots(self,x):
        if self.log[x]%3:
            return []
        return [self.exp[self.log[x]//3 + i*self.n//3] for i in range(3)]


def run(p,d):
    f = FF(p,d)
    one, zero, mul, pw, add = f.one, f.zero, f.mul, f.pow, f.add
    fixed = lambda x: x[1:] == zero[1:]
    norm = lambda z: mul(*z)
    random = Random(417+d)
    scalars = {}
    for a in range(1,p):
        scalars[f.log[f.scalar(a)]%3 if d != 3 else pow(a,(p-1)//3,p)] = a
    assert len(scalars) == 3
    counts = Counter()

    def hilbert(u):
        assert norm(u) == one
        seeds = [(one,zero,zero)] if d != 3 else [
            [pw(x,i) for x in roots] if i else [one]*3 for i in range(3)]
        for b in seeds:
            h = [add(b[i], mul(b[(i+1)%3],pw(u[i],-1)),
                     mul(b[(i+2)%3],u[(i+2)%3])) for i in range(3)]
            if zero not in h:
                assert all(h[(i+1)%3] == mul(u[i],h[i]) for i in range(3))
                return h
        raise AssertionError("Hilbert 90 failed")

    for _ in range(160):
        if d == 1:
            roots = [f.scalar(i) for i in random.sample(range(4,p),3)]
        else:
            x=random.choice(f.elements)
            if fixed(x):
                continue
            roots = [x,pw(x,p),pw(x,p*p) if d==3 else f.scalar(random.randrange(4,p))]
        P = [mul(*(add(x,f.scalar(-i)) for i in range(4))) for x in roots]
        if len(set(P)) < 3 or f.log[norm(P)]%3 or (d==3 and not fixed(f.roots(norm(P))[0])):
            continue
        Zs = [z for z in f.roots(norm(P)) if fixed(z)]
        assert len(Zs)==3
        for a in scalars.values():
            A=f.scalar(a)
            actual=all(f.log[mul(A,y)]%3==0 for y in P)
            hilbert_ok = resolvent_ok = False
            for Z in Zs:
                u = [mul(y,pw(Z,-1)) for y in P]
                h = hilbert(u)
                for m in f.roots(norm(h)):
                    if d==3 and not fixed(m):
                        continue
                    r = hilbert([mul(y,pw(m,-1)) for y in h])
                    assert all(mul(y,pw(r[(i+1)%3],3)) == mul(Z,norm(r)) for i,y in enumerate(P))
                    hscalar = mul(A,Z,norm(r))
                    if any(d!=3 or fixed(t) for t in f.roots(hscalar)):
                        hilbert_ok = True
                S, T = add(*u)[0], add(*(pw(y,-1) for y in u))[0]
                b,c,e = -9, -3*(S+T-6), -(S-3)*(T-3)
                disc = b*b*c*c-4*c**3-4*b**3*e-27*e*e+18*b*c*e
                assert (disc+27*(S*S*T*T-4*S**3-4*T**3+18*S*T-27))%p==0
                for X in range(p):
                    m = (3*X+S-3)%p
                    if m and (X**3-m*(3*X+T-3))%p==0 and pow(a*Z[0]*m,(p-1)//3,p)==1:
                        resolvent_ok = True
            assert actual == hilbert_ok
            if resolvent_ok != actual:
                assert actual and d==3
                for v in f.roots(mul(A,P[0])):
                    assert add(v,pw(v,p),pw(v,p*p)) == zero
                counts["trace zero"] += 1
            else:
                counts["yes" if actual else "no"] += 1
    return counts


if __name__=="__main__":
    for d,kind in enumerate(("split","quadratic pair","irreducible"),1):
        tally=Counter()
        for p in (13,19):
            tally.update(run(p,d))
        print(kind,dict(tally))
