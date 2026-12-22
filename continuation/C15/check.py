"""Small F3 checks for index-zero.md. No test of geometric or local inputs."""
from itertools import product


def rank(a):
    a = [[x % 3 for x in row] for row in a]
    r = 0
    for j in range(len(a[0])):
        i = next((i for i in range(r, len(a)) if a[i][j]), None)
        if i is None:
            continue
        a[i], a[r] = a[r], a[i]
        a[r] = [(x * a[r][j]) % 3 for x in a[r]]
        for i in range(len(a)):
            if i != r:
                a[i] = [(x - a[i][j]*y) % 3 for x, y in zip(a[i], a[r])]
        r += 1
    return r


def zero(m):
    return [[0]*m for _ in range(m)]


def insert(a, i, j, x):
    a[i][j], a[j][i] = x % 3, (-x) % 3


def test_a():
    count = 0
    for d, mu0, beta_zero in product(range(3), range(2), range(2)):
        k = 1+d
        j = k + beta_zero
        # first k rows are triples with optional last row mu0
        for unknown in product(range(3), repeat=k*(k-1)//2):
            a = zero(k+j+1)  # last row is v
            vals = iter(unknown)
            for i in range(k):
                for l in range(i+1, k):
                    insert(a, i, l, next(vals))
                insert(a, i, k+i, 1 if i < k-mu0 else 2)
            assert rank(a) == 2*k
            assert not any(a[-1])
            assert not beta_zero or not any(a[-2])
            count += 1
    return count


def test_b():
    count = 0
    for d, beta_zero in product(range(3), range(2)):
        m = 1+2*d+beta_zero
        # Coordinates F,n1,n2,...,nm. Old n entries may have arbitrary values.
        prefix = [0, 1] if beta_zero else [1]
        for ell0 in product(range(3), repeat=m-len(prefix)):
            ell = prefix + list(ell0)
            for n_f, n_1 in product(range(3), [1, 2]):
                b = zero(m+1)
                for i, value in enumerate(ell, 1):
                    insert(b, 0, i, value)
                if beta_zero:
                    a = next(a for a in [1, 2] if (n_f+a*n_1) % 3)
                    for i, value in enumerate(ell[1:], 2):
                        insert(b, 1, i, -a*value)
                    for i in range(3, m+1, 2):
                        insert(b, i, i+1, 1)
                    assert rank(b) == m
                    assert rank([row[1:] for row in b[1:]]) == m
                    assert all((x + a*y) % 3 == 0 for x,y in zip(b[0],b[1]))
                    for g, e in product([1,2],range(3)):
                        assert rank([[0,n_f+a*n_1],[g,e]]) == 2
                else:
                    for i in range(2, m+1, 2):
                        insert(b, i, i+1, 1)
                    assert rank(b) == m+1
                count += 1
    return count


def test_triples():
    # Primitive differences on dual pairs (rho,alpha),(b,alpha),(alpha,y).
    def images(a):
        return [[-c,-d,e-d] for c,d,e in a]
    count = 0
    for rows in product(list(product(range(3),repeat=3)), repeat=3):
        assert rank(rows) == rank(images(rows))
        count += 1
    return count


if __name__ == '__main__':
    print('A completions', test_a())
    print('B completions', test_b())
    print('triple families', test_triples())
