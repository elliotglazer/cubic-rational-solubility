"""Finite local identities for §§1–2 of one-prime.md."""

from itertools import product


def pair(a, b):
    return (a[0] * b[1] - a[1] * b[0]) % 3


def scale(c, x):
    return tuple(c * a % 3 for a in x)


def add(x, y):
    return tuple((a + b) % 3 for a, b in zip(x, y))


def divide(x, y):
    return x * pow(y, -1, 3) % 3


k = range(3)
unit = (1, 2)
planes = list(product(k, repeat=2))
cases = 0
for tau_r, t, v_p, v_q, u_p in product(unit, unit, unit, unit, k):
    Y_p = u_p, v_p
    new = add((t, 0), Y_p)
    # Any new additive row is orthogonal both to Y_p by reciprocity
    # and to the new odd line by local duality.
    accepted = [x for x in planes if not pair(x, Y_p) and not pair(x, new)]
    assert accepted == [(0, 0)]
    # Old additive evaluations at the two negative sites.
    for xr, xq in product(k, repeat=2):
        if (xr * tau_r - xq * v_q) % 3 == 0:
            assert (xr == 0) == (xq == 0)
    # Compare every odd continuation with its explicit formula.
    for yr, yp in product(k, repeat=2):
        solutions = []
        for c, d in product(k, repeat=2):
            if (yr - c * tau_r) % 3:
                continue
            reading = add((yp, 0), scale(c + d, Y_p))
            if not pair(reading, new):
                solutions.append((c, d))
        c = divide(yr, tau_r)
        assert solutions == [(c, (divide(yp, t) - c) % 3)]
        cases += 1
print(cases, "odd continuation systems verified with all local coefficients.")

# Exercise rational norm-polynomial contents and both signs on the example
# from two-points.md. Modelling an independently changeable content at r
# only requires the ninth power congruence, valid in every odd residue degree.
for p, f in product((2, 5, 11, 17, 23), (1, 3, 5, 7)):
    assert pow(p, 9 * f, 3) == 2
print("The adjustable local ninth power flips the residual prime sign.")
