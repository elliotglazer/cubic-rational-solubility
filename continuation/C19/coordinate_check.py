"""Exact local unit certificates for two diagonal covers of Cassels--Guy.

The finite-field count proving sufficiency above the cutoff is in
coordinates.md. All roots tested here are ordinary units, with a partial
derivative satisfying the strong Hensel inequality.
"""

from math import gcd, isqrt


def primes(limit):
    return [p for p in range(2,limit + 1)
            if all(p % q for q in range(2,isqrt(p)+1))]


def val(n,p):
    assert n
    ans = 0
    while n % p == 0:
        n //= p
        ans += 1
    return ans


def local(coeff,d,p):
    power = 1 + 2*val(d,p)
    mod = p**power
    units = {pow(i,d,mod):i for i in range(1,mod) if i % p}
    j = next(i for i in range(4) if coeff[i] % p)
    a,b,c = [i for i in range(4) if i != j]
    inv = pow(coeff[j],-1,mod)
    for x,x0 in units.items():
        for y,y0 in units.items():
            z = -(coeff[a]+coeff[b]*x+coeff[c]*y)*inv % mod
            if z not in units:
                continue
            P = [1]*4
            P[b],P[c],P[j] = x0,y0,units[z]
            assert all(t % p for t in P)
            assert sum(h*pow(t,d,mod) for h,t in zip(coeff,P)) % mod == 0
            assert power > 2*val(d*coeff[j]*P[j]**(d-1),p)
            return tuple(P)
    raise ArithmeticError((d,p))


def check(d,q):
    ps = set(primes(d**3+2))
    assert len(set(q))==3 and set(q)<=ps
    a,b,c = q
    coeff = (5,9*a**3,10*b**3,-12*(7*c)**3)
    bad = {2,3,5,7,a,b,c}
    cases = {p:local(coeff,d,p) for p in sorted(ps)
             if p in bad or p<gcd(d,p-1)**3+2}
    print('degree',d,'triple',q,'coefficients',coeff,
          'tested primes',len(cases))
    print({p:cases[p] for p in sorted(bad)})


if __name__ == '__main__':
    check(9,(11,13,17))
    check(18,(89,103,251))
