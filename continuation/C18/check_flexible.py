"""Verify the three finite-field certificates of flexible.md exactly."""

from explore_field import field


def check(l, a, b, d, r, s):
    # The two degrees are prime. Test Frobenius and all linear factors.
    f = field(l)
    q, poly = f["q"], f["poly"]
    mul, add, sub, power = f["mul"], f["add"], f["sub"], f["power"]
    sq, cubes, ninth = f["sq"], f["cubes"], f["nineth"]
    assert l in (5, 7) and power(3, q) == 3
    assert all((x**l - sum(c*x**i for i, c in enumerate(poly))) % 3
               for x in range(3))
    assert a and b and d == sub(2, b)
    assert r and sq[r] == add(1, a)
    if s:
        assert sq[s] == sub(1, a) and sq[r] != sq[s]
    else:
        assert sub(1, a) not in f["roots"]
    assert b in (r, add(r, s))

    def trace(x):
        t = 0
        for _ in range(l):
            t = add(t, x)
            x = cubes[x]
        assert t in (0, 1, 2)
        return t

    def linear(x):
        return sub(sub(mul(sq[r], cubes[x]), x), mul(sq[b], ninth[x]))

    def pair(x):
        return trace(mul(r, x)), trace(mul(s, x))

    kernel = [x for x in range(q) if not linear(x)]
    W = {linear(x) for x in range(q)}
    assert len(kernel) == 9 and len(W) == q//9
    assert len({pair(x) for x in W}) == (9 if s else 3)
    assert {sub(mul(sq[r], cubes[x]), x) for x in range(q)} == {
        x for x in range(q) if not pair(x)[0]}
    assert {sub(mul(sub(1, a), cubes[x]), x) for x in range(q)} == {
        x for x in range(q) if not pair(x)[1]}
    print("l, poly, a, b, d, r, s", l, poly, a, b, d, r, s)
    print("kernel", kernel)
    print("trace columns", [pair(linear(3**i)) for i in range(l)])


if __name__ == "__main__":
    check(5, 176, 110, 216, 77, 150)
    check(5, 95, 200, 153, 200, 234)
    check(7, 780, 216, 110, 216, 0)
