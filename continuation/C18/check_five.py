"""Exact depth-five check over l=1,3. Only the Python standard library is used."""

from itertools import product


def rank(rows):
    basis = {}
    for row in rows:
        for i, x in enumerate(row):
            x = row[i]
            if not x:
                continue
            if i not in basis:
                basis[i] = tuple(x * y % 3 for y in row)
                break
            row = tuple((a - x * b) % 3 for a, b in zip(row, basis[i]))
    return len(basis)


def check(l):
    # (Z/27)[pi]/(pi^6+3), with an optional a^3=a+1.
    n = 6 * l
    one = (1,) + (0,) * (n - 1)
    pi = (0,) * l + (1,) + (0,) * (n - l - 1)

    def add(x, y):
        return tuple((a + b) % 27 for a, b in zip(x, y))

    def times(c, x):
        return tuple(c * a % 27 for a in x)

    def mul(x, y):
        z = [0] * n
        for i, a in enumerate(x):
            if a == 0:
                continue
            for j, b in enumerate(y):
                if b == 0:
                    continue
                u, v = i // l + j // l, i % l + j % l
                m = a * b * (-3 if u >= 6 else 1)
                k = u % 6 * l
                if v >= 3:
                    z[k + v - 3] += m
                    z[k + v - 2] += m
                else:
                    z[k + v] += m
        return tuple(a % 27 for a in z)

    def power(x, j):
        ans = one
        while j:
            if j & 1:
                ans = mul(ans, x)
            x = mul(x, x)
            j //= 2
        return ans

    def inv(x):
        return power(x, (3**l - 1) * 81 - 1)

    def divide(x, j):
        for _ in range(j):
            assert not any(a % 3 for a in x[:l])
            x = x[l:] + tuple((-a // 3) % 27 for a in x[:l])
        return x

    def residue(x):
        return tuple(a % 3 for a in x[:l])

    def lift(x):
        return tuple(x) + (0,) * (n - l)

    def conj(x):
        return tuple((a * (-1) ** (i // l)) % 27 for i, a in enumerate(x))

    field = list(product(range(3), repeat=l))
    basis = [lift([int(i == j) for i in range(l)]) for j in range(l)]
    sq = {residue(power(lift(x), 2)): lift(x) for x in field[1:]}
    pi_powers = [power(pi, j) for j in range(11)]
    lam = pi_powers[3]
    zeta = times(14, add(lam, times(-1, one)))
    assert power(zeta, 3) == one
    roots = {x: inv(power(lift(x), 3**l)) for x in field[1:]}
    extract = {}
    for j in range(1, 10):
        k = j // 3 if j in (3, 6) else j
        generators = [add(one, mul(pi_powers[k], w)) for w in basis]
        extract[j] = {}
        for x in field:
            g = one
            for y, m in zip(generators, x):
                g = mul(g, power(y, m))
            if k < j:
                g = power(g, 3)
            digit = residue(divide(add(g, times(-1, one)), j))
            extract[j][digit] = inv(g)
        assert len(extract[j]) == 3**l

    def vector(x):
        x = mul(x, roots[residue(x)])
        out = []
        for j in range(1, 10):
            digit = residue(divide(add(x, times(-1, one)), j))
            if j < 9 and j not in (3, 6):
                out.extend(digit)
            if j == 9:
                # For l=3 the trace vanishes on 1,a and detects a^2.
                out.append(digit[-1])
            x = mul(x, extract[j][digit])
        return tuple(out)

    normalized = mul(zeta, inv(power(mul(add(one, times(-1, pi)),
                                         add(one, times(-1, pi_powers[2]))), 3)))
    divide(add(normalized, add(times(-1, one), pi_powers[7])), 9)
    assert vector(zeta) == vector(normalized)
    U = [vector(add(one, mul(pi_powers[j], w))) for j in (7, 8, 9) for w in basis]
    C = add(one, pi_powers[8])
    for B, b, a in ((C, 0, 1), (inv(C), 0, -1),
                    (mul(C, normalized), -1, 1), (mul(C, inv(normalized)), 1, 1)):
        rows, minus, expected = [], [], U[:]

        def point(z, depth):
            D = add(one, times(4, mul(power(z, 3), inv(B))))
            d = divide(D, 2 * depth)
            r = sq[residue(d)]
            for _ in range(4):
                r = times(14, add(r, mul(d, inv(r))))
            t = times(14, add(one, mul(pi_powers[depth], r)))
            if not any(residue(t)):
                t = add(one, times(-1, t))
            error = add(mul(B, mul(t, add(t, times(-1, one)))), times(-1, power(z, 3)))
            divide(error, 10)
            rows.append(vector(t))
            minus.append(vector(mul(t, inv(conj(t)))))

        for j in (1, 2, 3):
            for w in basis:
                point(mul(pi_powers[j], w), 0)
        assert rank(rows) == 2 * l + 1 == rank(rows + U)
        for s in field[1:]:
            v = add(one, times(-1, power(lift(s), 2)))
            point(times(-1, add(one, mul(pi_powers[2], v))), 3)
            x = inv(lift(s))
            fourth = times(14 * b, power(x, 3))
            fifth = times(14, add(add(times(a + 1, power(x, 3)), times(-1, x)),
                                   times(-b * b, power(x, 9))))
            expected.append(vector(add(one, add(mul(pi_powers[4], fourth),
                                                mul(pi_powers[5], fifth)))))
        defect = 0 if not b else (1 if l == 1 else 2)
        assert rank(rows + expected) == rank(rows) == 3 * l + 1
        assert rank(minus) == 2 * l + 1 - defect
        assert rank(rows + [vector(zeta), vector(C)]) == rank(rows)
        print("l", l, "b", b, "a", a, "rank", rank(rows),
              "anti projection", rank(minus), "defect", defect)


for degree in (1, 3):
    check(degree)
