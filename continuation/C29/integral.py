"""Arithmetic consistency checks for integral.md. No existence test beyond the stated boxes."""
from fractions import Fraction
from math import gcd, isqrt, prod


def cube(n):
    n = abs(n)
    lo, hi = 0, 1 << ((n.bit_length()+2)//3)
    while hi-lo > 1:
        mid = (lo+hi)//2
        if mid**3 <= n:
            lo = mid
        else:
            hi = mid
    return lo**3 == n


def prime(n):
    return n > 1 and all(n % i for i in range(2, isqrt(n)+1))


def valuations(n, q):
    assert n
    v = 0
    while n % q == 0:
        n //= q
        v += 1
    return v


def test_integral(B):
    total = hits = 0
    for a in range(1, B+1):
        for b in range(1, B+1):
            if gcd(a,b)>1 or a==b or a==3*b:
                continue
            D = a*a+3*b*b
            U = a*(a*a-9*b*b)
            V = 3*b*(a*a-b*b)
            assert U**2+3*V**2 == D**3
            for m in range(-B,B+1):
                for n in range(1,B+1):
                    if gcd(m,n)>1 or not m or abs(m)==n:
                        continue
                    P,Q = m**3+n**3, m**3-n**3
                    # R = (t-s^3)(s^3-t^{-1})/(1+s^3)^2 with t=u^3.
                    R = Fraction(2*(U**2-3*V**2)*(m*n)**3 - (m**6+n**6)*D**3,
                                 D**3 * P**2)
                    g = gcd(P,U)
                    p,c = P//g, U//g
                    A = c*c*Q*Q + 3*V*V*p*p
                    assert -R*(D*p)**3 == p*A
                    exact = cube(R.numerator) and cube(R.denominator)
                    reduced = (cube(p) and cube(A)) or (p%2==0 and cube(p//2) and cube(2*A))
                    assert exact == reduced
                    total += 1
                    hits += exact
    return total,hits


def test_two():
    total = 0
    for vp in range(1,12):
        for vq in range(1,12):
            if min(vp,vq)!=1:
                continue
            for vg in range(vp):
                e = vp-vg
                for V in range(1,25):
                    A = 2**(2*vq)+3*V**2*2**(2*e)
                    if (e+valuations(A,2))%3 == 0:
                        assert e%3 == 1
                    total += 1
    return total


def test_residues():
    good = [q for q in range(7,104,6) if prime(q) and pow(3,(q-1)//3,q)==1]
    assert good == [61,67,73,103]
    assert [prod(good[:i]) for i in (2,3,4)] == [4087,298351,30730153]
    for q in good:
        z = next(z for z in range(2,q) if (z*z+z+1)%q == 0)
        d = (z-z*z)%q
        assert (d*d+3)%q == 0
        for j,(a,b) in enumerate([(1,0),(1,1),(-1,1)]):
            u = (a+d*b)*pow(a-d*b,-1,q)%q
            assert pow(z,j,q)==u
            for k in range(3):
                m = pow(z,k,q)
                assert (m==1) == (k==0)
                assert ((m*m+m+1)%q==0) == (k!=0)
    return good


if __name__ == '__main__':
    print('integral comparisons, cubes',test_integral(16))
    print('2-adic valuation cases',test_two())
    print('first four admissible primes',test_residues())
