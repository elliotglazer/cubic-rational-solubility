"""Integer interval check for two particular twists of the Fermat cubic.
Python 3. No network, table files, or nonstandard libraries.
Mathematical inputs and normalization are in alderliefste-first-pairings.md.
"""
from fractions import Fraction as F
from math import comb, factorial, isqrt

if not __debug__:
    raise RuntimeError("Assertions must be enabled")

SCALE = 10**18


def lower(x):
    return (SCALE * x.numerator) // x.denominator


def upper(x):
    return -lower(-x)


def atan_bounds(n):
    # The alternating partial sum ends with a negative summand.
    s = sum(F((-1)**i, n**(2*i+1) * (2*i+1)) for i in range(16))
    return s, s + F(1, 33*n**33)


def base_bounds(conductor):
    # Machin's identity and integer square root enclose pi/sqrt(N).
    lo5, hi5 = atan_bounds(5)
    lo239, hi239 = atan_bounds(239)
    r = isqrt(conductor*SCALE*SCALE)
    lo = (16*lo5 - 4*hi239)*SCALE/(r+1)
    hi = (16*hi5 - 4*lo239)*SCALE/r
    assert 0 < lo < hi < 1
    exp_lo = sum((-hi)**j / factorial(j) for j in range(8))
    exp_hi = sum((-lo)**j / factorial(j) for j in range(9))
    return lower(exp_lo), upper(exp_hi)


def trace(prime, D):
    if (3*D) % prime == 0 or prime % 3 == 2:
        return 0
    # At all remaining primes count points on y^2 = x^3 + 16 D^2.
    # Euler's criterion gives the trace mod p. Hasse gives its unique
    # lift for p > 16. At 7 and 13 and for cross-checks, count directly.
    p = prime
    b = (16*D**2) % p
    residue = comb((p-1)//2, (p-1)//3)*pow(b, (p-1)//6, p) % p
    if p < 500:
        squares = [0]*p
        for y in range(p):
            squares[y*y % p] += 1
        exact = p - sum(squares[(x**3+b) % p] for x in range(p))
        assert exact % p == residue
        return exact
    a = residue if 2*residue < p else residue - p
    assert a*a <= 4*p
    return a


def coefficients(D, maximum):
    spf = list(range(maximum+1))
    for p in range(2, isqrt(maximum)+1):
        if spf[p] == p:
            for k in range(p*p, maximum+1, p):
                if spf[k] == k:
                    spf[k] = p
    a = [0]*(maximum+1)
    a[1] = 1
    for n in range(2, maximum+1):
        p = spf[n]
        if n == p:
            a[n] = trace(p, D)
        elif (3*D) % p:
            m = n//p
            a[n] = a[p]*a[m]
            if m % p == 0:
                a[n] -= p*a[m//p]
        # Every prime of bad reduction is additive, hence the others stay 0.
        assert abs(a[n]) <= 2*n
    return a


def interval(a, lo, hi):
    # All real endpoints below are integers in units of 1/SCALE.
    assert 0 < lo <= hi < SCALE
    l = h = SCALE
    s = t = 0
    for n, an in enumerate(a[1:], 1):
        l = l*lo // SCALE
        h = (h*hi+SCALE-1) // SCALE
        s += min(an*l, an*h) // n
        t += (max(an*l, an*h)+n-1) // n
    # |a_n| <= sqrt(n) tau(n) <= 2 n
    tail = (2*h*hi + SCALE-hi-1)//(SCALE-hi)
    return F(s-tail, SCALE), F(t+tail, SCALE)


def analytic_check(D, N, count):
    a = coefficients(D, count)
    lo, hi = base_bounds(N)
    half = interval(a, lo, hi)
    twice = interval(a, lo**4//SCALE**3, (hi**4+SCALE**3-1)//SCALE**3)
    # Both possible values G(2) +/- G(1/2) are nonzero.
    assert twice[0] > 0 and half[0] > twice[1]
    # The following output is rounded outwards. The asserts are exact.
    def report(I):
        return (I[0]*10000//1, -(-I[1]*10000//1))
    print("D =", D, "N =", N, "terms =", count)
    print("intervals in units of 1/10000: G(2)", report(twice),
          "G(1/2)", report(half))


def independent(D, P, Q, primes):
    # Test P, Q, P+Q, P-Q representing all 4 projective directions.
    for x,y in (P,Q):
        assert y*y == x**3 - 432*D*D
    x1,y1 = P
    x2,y2 = Q
    xs = [F(x1), F(x2)] + [
        F(y1+s*y2, x1-x2)**2 - x1-x2 for s in (-1, 1)
    ]
    for x,p in zip(xs,primes,strict=True):
        assert p in (5, 7, 11, 13)
        assert x.denominator % p
        assert all(((z**3+64*D*D)*x.denominator-x.numerator*z*z)%p
                   for z in range(p))
    print("D =", D, "independent modulo phi, x coordinates =", xs)


if __name__ == "__main__":
    assert 523 % 9 == 1 and all(523 % p for p in range(2,23))
    assert pow(3,174,523) == 1
    independent(523, (1569,61191), (1164,38196), (5,5,7,11))
    analytic_check(523**2, 27*523**2, 15000)
    assert pow(2,14,43) == 1
    assert 11**2 == (-12)**3+43**2 and 172**2 == 43**3-27*43**2
    assert all((z**3-43*z*z+7396)%5 for z in range(5))
    analytic_check(86**2, 9*86**2, 1800)
