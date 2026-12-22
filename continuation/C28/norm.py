"""Small exact checks for §§5, 11 and 17. Needs only Python's standard library."""

from math import isqrt, prod


def prime(value):
    return value >= 2 and all(value % n for n in range(2, isqrt(value) + 1))


def admissible_primes(maximum, exponent):
    coefficient = 3**exponent
    for p in range(2, maximum + 1):
        if p % 3 != 1 or not prime(p):
            continue
        for v in range(1, isqrt(4 * p // coefficient) + 1):
            w = 4 * p - coefficient * v**2
            if isqrt(w) ** 2 == w:
                yield p
                break


def minimum_pair(exponent, expected):
    # Any prime in a pair of product at most "expected" is covered here.
    lower = (3**exponent + 3) // 4
    primes = list(admissible_primes(expected // lower, exponent))
    print("3^%d, prime list through %d:" % (exponent, expected // lower), primes)
    assert len(primes) >= 3
    assert prod(primes[:3]) > expected
    mutual = [(p * q, p, q) for p in primes for q in primes
              if p < q and p*q <= expected and
              pow(p, (q-1)//3, q) == pow(q, (p-1)//3, p) == 1]
    print("First mutual pair, product:", min(mutual))
    assert min(mutual)[0] == expected
    print("Height lower bound:", (expected + 1) // 2)


if __name__ == "__main__":
    for p, target in ((7, 4), (13, 12)):
        count = 1 + sum((y*y - x**3 + 1) % p == 0
                        for x in range(p) for y in range(p))
        print("E: y^2=x^3-1 over F_%d has %d points." % (p, count))
        assert count == target
    assert not any((w*w + u**4 + 6*u*u*v*v - 3*v**4) % 9 == 0
                   for w in range(9) for u in range(9) for v in range(9)
                   if u % 3 or v % 3)
    print("Partner square-class -1 excluded modulo 9.")
    minimum_pair(5, 73*103)
    minimum_pair(7, 547*619)
