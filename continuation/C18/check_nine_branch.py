"""Integral reduction of binary forms in §3 of nine-branch.md."""
def reduce_form(a, b, c):
    assert 3*a*c - b*b == 2 and min(a, c) > 0

    def pair(first, second):
        i, j = first
        k, l = second
        return a*i*k + b*(i*l+j*k) + 3*c*j*l

    def shift(v, u, times):
        return tuple(x+times*y for x, y in zip(v,u))

    first, second = (1,0), (0,1)
    while True:
        m = pair(first, first)
        second = shift(second, first, -((2*pair(first, second)+m)//(2*m)))
        if pair(second, second) >= m:
            break
        first, second = second, tuple(-x for x in first)
    assert m == 1 and pair(first, second) == 0
    if first[0] % 3 != 1:
        first, second = tuple(-x for x in first), tuple(-x for x in second)
    second = shift(second, first, -second[0])
    assert second[0] % 3 == 0 and second[1] % 3 == 1
    coeff = pair(first, second)
    second = shift(second, first, -3*((coeff+1)//3))
    if pair(first, second) == 1:
        second = tuple(-x for x in second)
    assert pair(first, second) == -1 and pair(second, second) == 3
    s, t = first
    u, v = second
    determinant = s*v - t*u
    assert abs(determinant) == 1
    assert s % 3 == 1 and u % 3 == 0 and (v - determinant) % 3 == 0
    return determinant


if __name__ == '__main__':
    counts = {-1: 0, 1: 0}
    for b in range(-500, 501):
        d = b*b + 2
        if d % 3:
            continue
        for a in range(1, 501):
            if d % (3*a) == 0:
                c = d//(3*a)
                counts[reduce_form(a, b, c)] += 1
    print(counts, sum(counts.values()), 'reductions')
    assert counts[-1] == counts[1] and counts[1] > 0
