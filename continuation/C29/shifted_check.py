"""Local residue checks for shifted-row.md and mixed-control.md section 6.

No global cross-ratio cube is asserted in this local approximation experiment.
"""
from itertools import product
from math import isqrt


def prime(p):
    return p > 1 and all(p % i for i in range(2, isqrt(p)+1))


def root_of_unity(p, precision):
    z = next(z for z in range(2, p) if (z*z+z+1) % p == 0)
    derivative = pow(2*z+1, -1, p)
    for a in range(2, precision+1):
        z = (z - (z*z+z+1)*derivative) % p**a
    assert not (z*z+z+1) % p**precision
    return z


def combine(congruences):
    x, m = 0, 1
    for residue, modulus in congruences:
        x += m*((residue-x)*pow(m, -1, modulus) % modulus)
        m *= modulus
    return x


def label(x, p, z):
    assert x != 0
    v = 0
    while not x % p:
        v += 1
        x //= p
    unit = pow(x, (p-1)//3, p)
    return v, next(i for i in range(3) if pow(z, i, p) == unit)


def add(*terms):
    return tuple(sum(c*x[i] for c,x in terms) % 3 for i in (0,1))


def weighted(factors, j):
    return add(*((i**j,x) for i,x in enumerate(factors)))


def test_local():
    profiles = list(product(range(3), range(3), (1,2)))
    primes = [p for p in range(13,3000,3)
              if prime(p) and pow(3, (p-1)//3, p) == 1]
    assert len(primes) >= len(profiles)
    places = list(zip(primes, profiles)) + [(7,None)]
    s_conditions = [(0, 3**4)]
    v_conditions = [(0, 3**4)]
    for p, profile in places:
        mod = p**16
        z = root_of_unity(p,16)
        if profile is None:
            s = p**3
            u = s*(1-p**3*pow(3,-1,mod)) % mod
        else:
            j,k,h = profile
            c = -2*pow(9,-1,p) % p
            s = pow(z,k,mod)*(1+p**h+c*p**(2*h)) % mod
            u = pow(z,j,mod)*(1+p**h) % mod
        v = (u-1)*pow((z*z-z)*(u+1),-1,mod) % mod
        s_conditions.append((s,mod))
        v_conditions.append((v,mod))
    s = combine(s_conditions)
    v = combine(v_conditions)
    zero = (0,0)
    for p, profile in places:
        mod = p**16
        z = root_of_unity(p,16)
        lam = z*z-z
        u = (1+lam*v)*pow(1-lam*v,-1,mod) % mod
        def L(x):
            return label(x % mod,p,z)
        D,E,C,S = [[L(val(i)) for i in range(3)] for val in (
            lambda i: u-z**i*s, lambda i: u*s-z**i,
            lambda i: u+z**i, lambda i: s+z**i)]
        d,e,c,r = (weighted(F,0) for F in (D,E,C,S))
        assert add((1,d),(1,e),(-2,r)) == zero
        assert add((1,c),(-1,r)) == zero
        alpha = add((1,r),(-1,d))
        b = add(*((1,weighted(F,1)) for F in (D,E,C)))
        beta = add((-1,weighted(D,1)),(1,weighted(E,1)),
                   (1,weighted(S,1)),(-1,L(z)))
        psi = add((1,L(3)),*((-1,weighted(F,2)) for F in (D,E,C,S)))
        if profile is None:
            assert alpha == zero and beta == b != zero and beta[0] == 0
            assert psi[0] == 0
            assert (b[1]-beta[1]) % 3 == 0
        else:
            j,k,h = profile
            assert alpha[0] == h
            assert b == add((-k,alpha))
            assert beta == add((-j,alpha))
            assert psi == add((-j*k,alpha))
    print("Local CRT checked", len(profiles),
          "coupled patterns, one active k'=0, and individual local cubes")
    # Give an explicit witness against confusing local approximation with
    # the global cube test. The norm-one parameter is (1+lambda*v)/(1-lambda*v).
    bad = None
    for p in range(13,1000,3):
        if not prime(p) or p in dict(places):
            continue
        a = (1+3*v*v)**3*(1+s**3)**2 % p
        if a:
            r = (4*s**3*(1-9*v*v)**2*pow(a,-1,p)-1) % p
            if r and pow(r,(p-1)//3,p) != 1:
                bad = p
                break
    assert bad
    print("CRT sample fails the global cube condition at",bad)


def test_affine():
    count = 0
    for s,u,h,b0,a in product((1,-1),range(3),range(3),range(3),range(3)):
        B = -s*(b0+h)
        A = a+s*B*u
        assert (a-A+s*B*u)%3 == (b0+s*B+h)%3 == 0
        for eps1,eps2 in product((1,-1),repeat=2):
            columns = [(eps*D*(D-B+u-s*h), eps*D)
                       for D,eps in ((1,eps1),(-1,eps2))]
            assert (columns[0][0]*columns[1][1] -
                    columns[0][1]*columns[1][0]) % 3
            count += 1
    print("Independent affine control matrices",count)


if __name__ == "__main__":
    test_local()
    test_affine()


def test_fifth_control():
    count = 0
    for h0,c0,c1,n0,n1,h1,h2 in product(range(3),repeat=7):
        if not (n0*h2-n1*h1)%3 or not (c0+h0)*(c1+h0)%3:
            continue
        for eps0, eps1 in product((1,-1), repeat=2):
            p = [eps0*(c0+h0)*n0,eps0*(c0+h0)*h1]
            q = [eps1*(c1+h0)*n1,eps1*(c1+h0)*h2]
            assert len({tuple((x*a+y*b)%3 for a,b in zip(p,q))
                        for x,y in product(range(3),repeat=2)}) == 9
            count += 1
    print("Independent fifth control matrices",count)


if __name__ == "__main__":
    test_fifth_control()
