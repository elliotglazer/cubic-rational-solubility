"""Finite Hermitian congruence checks for six-arbitrary.md, §§3 and 4."""
from itertools import product


# Elements of Z[zeta]/9 written a+b*zeta.
def add(x, y):
    return ((x[0] + y[0]) % 9, (x[1] + y[1]) % 9)


def scale(k, x):
    return (k * x[0] % 9, k * x[1] % 9)


def sub(x, y):
    return add(x, scale(-1, y))


def mul(x, y):
    a, b = x
    c, d = y
    return ((a*c - b*d) % 9, (a*d + b*c - b*d) % 9)


def norm(x):
    a, b = x
    return (a*a - a*b + b*b) % 9


def lam_residue(x):
    return sum(x) % 3


def mod_three(x):
    return tuple(a % 3 for a in x)


def main():
    mu = ((1, 0), (0, 1), (8, 8))
    units = [x for x in product(range(9), repeat=2) if lam_residue(x)]
    scalars = [u for u in range(9) if u % 3]
    assert len(units) == 54
    assert all(norm(x) % 3 == 1 for x in units)
    assert norm((1, 2)) == 3
    good = bad = 0
    for a, b, x in product(scalars, scalars, units):
        nw = (a + b * norm(x)) % 3
        if a % 3 == b % 3:
            # Norm of w is a unit and z pairs integrally with w.
            assert nw != 0 and (a - b * norm(x)) % 3 == 0
            assert 2 * lam_residue(x) % 3 != 0
            good += 1
        else:
            # Opposite norm signs cannot give a cyclic discriminant.
            assert (a*b) % 3 == 2 and nw == 0
            bad += 1
    tested = 0
    for r, s, x in product(mu, mu, units):
        if r == s:
            continue
        av = scale(5, add(r, s))  # 5 = inverse of 2 mod 9.
        assert lam_residue(sub(r, s)) == 0 and mod_three(sub(r, s)) != (0, 0)
        assert mod_three(av) not in (mod_three(r), mod_three(s))
        assert mod_three(av) == mod_three(next(t for t in mu if t not in (r, s)))
        # Difference on z is (r-av)(1,x)/3, an integral multiple of w.
        assert lam_residue(sub(r, av)) == 0
        assert mul(sub(r, av), x) == mul(sub(av, s), x)
        tested += 1
    print(f"Passed {good} first and {bad} complementary norm checks,"
          f" plus {tested} discriminant actions.")


if __name__ == "__main__":
    main()
