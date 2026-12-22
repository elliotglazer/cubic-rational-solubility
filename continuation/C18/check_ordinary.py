"""Exact F3 linear algebra for ordinary.md. No arithmetic existence claim."""
from itertools import combinations, product


def add(a, b, scale=1):
    assert len(a) == len(b)
    return [(x + scale * y) % 3 for x, y in zip(a, b)]


def dot(a, b):
    assert len(a) == len(b)
    return sum(x*y for x, y in zip(a, b)) % 3


def reduce_rows(rows):
    basis = {}
    for row in rows:
        v = [x % 3 for x in row]
        for i, old in basis.items():
            if v[i]:
                v = add(v, old, -v[i])
        if not any(v):
            continue
        i = next(j for j in range(len(v)) if v[j])
        v = [v[i]*x % 3 for x in v]
        for j, old in list(basis.items()):
            if old[i]:
                basis[j] = add(old, v, -old[i])
        basis[i] = v
    return basis


def rank(rows):
    return len(reduce_rows(rows))


def unit(i, n):
    return [int(i == j) for j in range(n)]


def solve(rows, rhs):
    a = reduce_rows([v + [r] for v, r in zip(rows, rhs)])
    n = len(rows[0])
    assert n not in a
    return [a[i][-1] if i in a else 0 for i in range(n)]


def kernel(rows):
    a = reduce_rows(rows)
    n = len(rows[0])
    return [[(-a[j][i] % 3 if j in a else int(i == j)) for j in range(n)]
            for i in range(n) if i not in a]


def extend(rows, candidates, count):
    old = rows.copy()
    assert rank(old) == len(old)
    for c in candidates:
        if len(old) == count:
            break
        if rank(old + [c]) > len(old):
            old.append(c)
    assert len(old) == count
    return old[len(rows):]


def costs(pairs):
    r, d = map(list, zip(*pairs))
    s = add(r, d, -1)
    ell = [(x*x-t*t) % 3 for x, t in pairs]
    j = [x*(x+t) % 3 for x, t in pairs]
    return [1]*len(r), r, d, s, ell, j


def compatible(pairs):
    one, r, d, s, ell, j = costs(pairs)
    return rank([one, r, ell]) == 3 and rank([one, r, s, j]) == 4


def check(pairs):
    m = len(pairs)
    one, r, d, s, ell, j = costs(pairs)
    u = solve([one, s, r, j], [0, 0, 0, 1])
    assert dot(u, d) == 0
    theta = solve([one, r, ell], [0, -1, 0])
    mu = solve([one, r, ell], [0, 0, 1])
    extra = extend([one, s, r], kernel([u]), m-1)

    # A is the scalar line. B is unramified on coupled sites and is the
    # middle sigma line on direct sites. Local pairing <B,A> = 1.
    l = 3 + 2*(len(extra)+3)
    c = [0, 0, 1] + [0]*(l-3)
    n = m+l
    zero = [0]*n
    s0 = s + unit(0, l)
    C1 = [1]*n
    C2 = one + [0]*l
    C3 = d + [-a for a in c]
    W = [C1, s0, C2, C3]
    assert rank(W) == 4

    def opposite_pair(i):
        return add(unit(3+2*i, l), unit(4+2*i, l), -1)

    def make_test(v, i):
        sup = opposite_pair(i)
        sup[0] = -dot(v, s) % 3
        sup[2] = dot(v, d)
        sup[1] = (-sup[0]-sup[2]) % 3
        return zero + v + sup

    alpha = C2 + zero
    beta = r + [0]*l + zero
    tests = [alpha, beta, make_test(theta, 0), make_test(mu, 1)]
    for i, v in enumerate(extra):
        tests.append(v + [0]*n + opposite_pair(2+i))
    x = [0]*m + opposite_pair(len(extra)+2) + u + [0]*l
    H = tests + [x]
    fixed = [v[n:] for v in H[2:]]
    assert all(dot(a, b) == 0 for a in fixed for b in W)
    inputs = extend(fixed, kernel(W), n-4)
    outputs = extend([x[m:n]], kernel([[1]*l, c]), l-2)
    assert len(inputs) == len(outputs)
    for i in range(2):
        inputs.append(solve(W, [0, 0] + unit(i, 2)))
        outputs.append(solve([[1]*l, c], unit(i, 2)))
    for z, a in zip(inputs, outputs):
        # Allow a nontrivial old scalar component in every free lift.
        old = [(2*z[i] + z[(i+1) % n] + z[-2]) % 3 for i in range(m)]
        H.append(old + a + z)
    assert len(H) == rank(H) == n
    assert rank([h[n:] for h in H]) == n-2
    assert rank([h[m:n] for h in H]) == l
    for h in H:
        assert dot(h[n:], C1) == dot(h[n:], s0) == 0
        assert dot(h[n:], C2) == sum(h[m:n]) % 3
        assert dot(h[n:], C3) == dot(h[m:n], c)

    # B-grade f projection is in H with zero supplementary B entries.
    # Its middle (-f_A,f_B) on the first m sites can be completed in
    # J=H^perp iff all the tests kill it. Pure g contributes dimension 2.
    def middle(v):
        return [(-a) % 3 for a in v[:m]] + v[n:n+m]

    def read(v, z):
        return (dot(v[n:n+m], z[:m]) - dot(v[:m], z[m:])) % 3

    # Compute F independently of the chosen basis of H.
    coords = list(map(list, zip(*(h[n+m:] for h in H))))
    F = [[dot(col, a) for col in zip(*H)] for a in kernel(coords)]
    mat = [[read(v, middle(f)) for f in F] for v in tests]
    assert len(F) == m and rank(mat) == m-2
    for row in (alpha, x):
        assert all(read(v, middle(row)) == 0 for v in tests)
    assert rank([alpha, x]) == 2
    # A-grade middle kernel, with g-plane dimension 2 already separate.
    # Revise mu by a combination of beta and the extra tests.
    correction = [1] + list(range(4, len(tests)))
    coefs = solve([[mat[i][a] for i in correction] for a in range(m)], mat[3])
    M = tests[3]
    for i, b in zip(correction, coefs):
        M = add(M, tests[i], -b)
    assert all(read(M, middle(f)) == 0 for f in F)
    assert read(M, ell + [0]*m) == 1
    assert read(tests[2], middle(beta)) == 1
    assert read(M, middle(beta)) == 0
    assert read(j + [0]*l + zero, middle(x)) == 2
    return int(any(coefs))


if __name__ == '__main__':
    types = list(product(range(3), repeat=2))
    counts = []
    examples = []
    for size in range(4, 10):
        valid = [a for a in combinations(types, size) if compatible(a)]
        counts.append(len(valid))
        examples.extend(valid[:3])
    examples.extend([examples[0] + (types[0],)*k for k in (2, 7, 12)])
    corrections = sum(map(check, examples))
    print('Valid type subsets of sizes 4..9:', counts)
    print('Checked graphs:', len(examples), 'nonzero corrections:', corrections)
