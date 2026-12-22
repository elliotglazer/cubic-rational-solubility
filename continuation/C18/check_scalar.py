"""Compare the closed Kummer formulas with the original exact enumeration."""
from pathlib import Path

project = Path(__file__).resolve().parents[2]
source = project / "checks/scalar-plane.py"
definitions, marker, _ = source.read_text().partition("\nmake_K_zero=")
assert marker
table = {}
exec(compile(definitions, str(source), "exec"), table)
make, rep, span, neg = (table[s] for s in ("make", "rep", "span", "neg"))

# F_9 = F_3[i]. Its prime field uses imaginary coordinate zero.
zero, one = (0, 0), (1, 0)


def add(*entries):
    return tuple(sum(x) % 3 for x in zip(*entries))


def mul(x, y):
    a, b = x
    c, d = y
    return (a * c - b * d) % 3, (a * d + b * c) % 3


def power(x, n):
    result = one
    for _ in range(n):
        result = mul(result, x)
    return result


def divide(x, y):
    assert y != zero
    return mul(x, power(y, 7))


def tr(x):
    return dim * x[0] % 3


def digits(v):
    x, y, z, w = rep[(0,) + v[1:]]
    assert (x % 3, z % 3) == one
    a = (y % 3, w % 3)
    b = add(((1 - x) // 3, -z // 3), power(a, 2))
    ta = table["pw"]((a[0], 0, a[1], 0), 9)
    h = tr(((ta[0] - y) // 3, (ta[2] - w) // 3))
    return a, b, h


def unit_member(C, v):
    assert v[0] == 0
    a, b, h = digits(v)
    c, c2, hC = digits(C)
    if C[0] == 1:
        return a == zero and (h + tr(mul(c, b))) % 3 == 0
    if C[0] == 2:
        predicted = add(mul(a, add(power(c, 2), c2)),
                        mul(c, power(a, 2)), power(a, 3))
        return b == neg(mul(c, a)) and (h + tr(predicted)) % 3 == 0
    if c != zero:
        ratio = divide(a, c)
        predicted = add(mul(ratio, add(c2, one, power(c, 2))),
                        neg(power(ratio, 3)), neg(divide(power(a, 3), c)))
        return b == predicted
    roots = [r for r in field if r != zero and power(r, 2) == add(one, c2)]
    if not roots:
        return a == zero
    r = roots[0]
    if a == zero:
        return tr(mul(r, b)) == 0
    return a in roots and (tr(mul(a, b)) + hC) % 3 == 0


def intersection_dimension(C):
    c, c2, hC = digits(C)
    if C[0]:
        return 1
    if c != zero:
        return 2 + int(tr(divide(one, c)) == 0)
    if c2 == zero:
        return dim + int(hC == 0)
    squares = {power(x, 2) for x in field if x != zero}
    return dim + 1 - int(add(one, c2) in squares) - int(add(one, neg(c2)) in squares)


for dim in (1, 2):
    D = make(dim)
    field = [(x, y) for x in range(3) for y in range(3 if dim == 2 else 1)]
    units = [v for v in D if not v[0]]
    assert len(set(map(digits, units))) == len(units)
    counts = {}
    for C in D:
        actual = span(D[C])
        expected_units = {v for v in units if unit_member(C, v)}
        actual_units = {v for v in actual if not v[0]}
        assert actual_units == expected_units, (C, actual_units ^ expected_units)
        assert C in actual
        assert len(actual) == len(actual_units) * (3 if C[0] else 1)
        d = intersection_dimension(C)
        assert len(actual & span(D[neg(C)])) == 3 ** d, C
        counts[d] = 1 + counts.get(d, 0)
    print("Residue degree", dim, "classes", len(D), "intersection census", counts)
