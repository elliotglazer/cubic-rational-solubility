"""Finite checks for paired-delta.md, independent of the local existence claims."""
from itertools import product


F = range(3)


def graph_action(state, alpha, beta):
    d, h, m, f, g = state
    return ((d + alpha*m + alpha**2*f - beta*g) % 3,
            (h + beta*f) % 3, (m - alpha*f) % 3, f, g)


def frame(state, c):
    d, h, m, f, g = state
    return (d, (h+c*m-2*c*c*g) % 3, (m-c*g) % 3, f, g)


def qform(state):
    d, h, m, f, g = state
    return (m*m + 2*(d*f+h*g)) % 3


def mark(a, b):
    return (a*b % 3, a, b, 0, -a % 3)


def frame_check():
    count = 0
    for a, b, c in product(F, repeat=3):
        bb = (b-c*a) % 3
        for state in product(F, repeat=5):
            assert frame(graph_action(state, a, b), c) == graph_action(frame(state, c), a, bb)
            assert qform(frame(state, c)) == qform(state)
            count += 1
        v = (0, 0, 0, -c % 3, 0)
        new = tuple((i+j-k) % 3 for i, j, k in zip(
            frame(mark(a, b), c), graph_action(v, a, bb), v))
        assert new == mark(a, bb)
    return count


def rank(rows):
    rows = [list(row) for row in rows]
    pivot = 0
    for p in range(len(rows[0])):
        chosen = next((j for j in range(pivot, len(rows)) if rows[j][p] % 3), None)
        if chosen is None:
            continue
        rows[pivot], rows[chosen] = rows[chosen], rows[pivot]
        rows[pivot] = [(x*rows[pivot][p]) % 3 for x in rows[pivot]]
        for j in range(pivot+1, len(rows)):
            rows[j] = [(x-y*rows[j][p]) % 3 for x, y in zip(rows[j], rows[pivot])]
        pivot += 1
    return pivot


def rank_check():
    counts = [0, 0]
    # Every possible nonempty subset of the 9 types (r,B/A).
    types = list(product(F, repeat=2))
    for mask in range(1, 1 << 9):
        sites = [pair for j, pair in enumerate(types) if mask & (1 << j)]
        if len({r for r, _ in sites}) < 2:
            continue
        cols = [(r, (r-t*b) % 3) for r, b in sites for t in [1, -1]]
        r, s = map(list, zip(*cols))
        m = len(cols)
        n = 2 + int(any(b for _, b in sites))
        assert rank([[1]*m, s, r]) == n
        for e, f, g in product([1, 2], repeat=3):
            k, y = f*g % 3, -e*f % 3
            # The cost readings on the m ordinary sites and the single active site.
            sigma = [1]*m+[0]
            yy = s+[y]
            cf = [-a % 3 for a in r]+[-f*e % 3]
            cg = [0]*m+[-g*e % 3]
            assert rank([sigma, yy, cf, cg]) == n+1
            if n == 2:
                assert not any((a+b+k*c) % 3 for a, b, c in zip(yy, cf, cg))
                assert (-e*y + f+k*g) % 3 == 0
                assert (e - (f+k*g)*y) % 3 == 0
            counts[n-2] += 1
    return counts


def local_check():
    # split direct coordinates (unramified, ramified), tau=(0,1), rho=(r,0)
    def det(v, w):
        return (v[0]*w[1] - v[1]*w[0]) % 3
    count = 0
    for t, r, u, y, mu in product([1, 2], [1, 2], F, F, [1, 2]):
        sigma = (mu*r, mu*t)
        # k(y*tau)+u*y*tau = u*y*sigma before rescaling by mu.
        assert det(sigma, (u*y*r, u*y*t)) == 0
        assert len({det(sigma, (0, x*t)) for x in F}) == 3
        count += 1
    return count


if __name__ == "__main__":
    print("signed frame states", frame_check())
    print("rank-two and rank-three configurations", rank_check())
    print("direct trial corrections", local_check())
