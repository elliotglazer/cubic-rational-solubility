"""Picard obstruction for the remaining candidate quadratic twists.
Python 3 and SymPy. Columns are cocycles. Each Eisenstein scalar
acts on the two columns of coefficients in the basis 1, zeta.
"""
from sympy import Matrix, eye, zeros, diag


def quotient(X):
    n = X.rows
    Y = X.row_join(eye(n))
    C = Y[:, list(Y.rref()[1])]
    assert C.shape == (n, n)
    r = X.rank()
    return C.inv()[r:, :], C[:, r:]


def braid(M, word):
    M = list(M)
    n, m = len(M), M[0].rows
    N = eye(m * n)
    X = [N[i*m : (i+1)*m, :] for i in range(n)]
    for letter in word:
        i = abs(letter)-1
        A, B = M[i:i+2]
        U, V = X[i:i+2]
        if letter > 0:
            L = A * B * A.inv()
            M[i:i+2] = [L, A]
            X[i:i+2] = [(eye(m)-L)*U + A*V, U]
        else:
            M[i:i+2] = [B, B.inv()*A*B]
            X[i:i+2] = [V, B.inv()*(U+(A-eye(m))*V)]
    return M, Matrix.vstack(*X)


def rev(word):
    return [-x for x in reversed(word)]


w = Matrix([[0, -1], [1, -1]])
Z = [w, w, w, w**2]
zq, zs = quotient(Matrix.vstack(*[A-eye(2) for A in Z]))


def zm(word):
    M, X = braid(Z, word)
    assert M == Z
    return zq * X * zs


def omega(i):
    return diag(*([w**(i % 3)] * 3))


def mer(i):
    word = list(range(-3, -i))
    return zm(word + [i, i] + rev(word))


from sympy import expand, factor, symbols
from itertools import product,combinations_with_replacement,combinations
u,h=symbols("u h")
labels=[u,u-1,u-h,1]
names="01hI"
cls=[(1,1),(1,0),(0,1),(0,0)]
def add(a,b,i=1):return tuple((s+i*t)%3 for s,t in zip(a,b))
quad={x:[] for x in product(range(3),repeat=2)}
for i,j in combinations_with_replacement(range(4),2):
    quad[add(cls[i],cls[j])].append((labels[i]*labels[j],names[i]+names[j]))

from itertools import permutations


def key(v):
    return tuple(sorted(tuple(sorted(w)) for w in (v[:2], v[2:])))


def orbit(v):
    p = {frozenset([0,3]), frozenset([1,2])}
    for g in permutations(range(4)):
        if frozenset(g[t] for t in (0,3)) not in p:
            continue
        def transf(m):
            return ''.join(sorted((names[g[names.index(n)]] for n in m), key=names.index))
        yield key([transf(m) for m in v])


def candidates():
    for shift in quad:
        for a,b in combinations([(1,1),(1,0),(0,1),(1,2)],2):
            for m in product(*[quad[add(shift,v,w)] for v in (a,b) for w in (1,-1)]):
                q, words = zip(*m)
                M = Matrix([[expand(qi).coeff(u,i) for qi in q] for i in range(3)])
                k = M.nullspace()
                if len(k) != 1:
                    assert len(k) == 2 and set.intersection(*map(set,words))
                elif all(k[0]):
                    T = factor(k[0][0]*q[0]+k[0][1]*q[1])
                    T = factor(T/T.as_poly(u).LC())
                    yield shift, words, T



representatives = [
    ((0,0),('0I','00','1I','11'),u*(u-1)),
    ((0,0),('1I','11','hI','hh'),(u-h)*(u-1)),
    ((1,0),('11','II','00','hI'),2*h+u**2-2*u),
    ((1,2),('11','hI','01','II'),-h+u**2-u+1),
    ((1,0),('11','II','0I','0h'),u*(u-2)),
    ((1,1),('00','II','01','hI'),u**2-h),
    ((1,1),('00','II','11','hh'),u**2-h),
    ((1,1),('01','hI','0h','1I'),u**2-h)
]
seen = set()
keys = set()
for shift, words, T in candidates():
    seen.add(min(orbit(words)))
    for d, v, H in representatives:
        if shift == d and words == v:
            assert factor(T-H) == 0
            keys.add(min(orbit(words)))
assert seen == keys and len(keys) == 8

cases = [
    ([1,2,0,3,0], [([1,1],[1,2]*3+[2,2]), ([],[3,4,3]),
                    ([2,2],[-3,2,2,3])], [1,1,-1,2,-1]),
    ([1,0,0,2,3], [([2,2],[1,1]+[3,4]*3+[3,3]), ([],[2]),
                    ([1,1],[-3,2,1,1,-2,3])], [1,-1,-1,0,2]),
    ([1,2,3,0], [([1,1],[1,1]), ([2,2],[2,2]),
                 ([],[-2,3,3,2])], [0,1,2,-1])
]
from itertools import product


def family(indices, paths, exps, s):
    M = [omega(j + s*[0,1,-1,-1][i])*(mer(i) if i else eye(6))
         for i,j in zip(indices, exps)]
    m = 6
    uq, us = quotient(Matrix.vstack(*[A-eye(m) for A in M]))
    n = us.cols
    assert n == (len(M)-1)*m
    mons = []
    for zw, uw in paths:
        G = zm(zw)
        T, X = braid(M, uw)
        assert all(G*A == B*G for A, B in zip(T, M))
        mons.append(uq*diag(*([G]*len(M)))*X*us)
    constraints = []
    prod, blocks = eye(m), []
    for i, A in enumerate(M):
        blocks.append(prod)
        prod = prod*A
    for i, A in enumerate(M + [prod]):
        L = (A-eye(m)).T.nullspace()
        if L:
            Z = us[m*i:m*(i+1), :] if i < len(M) else Matrix.hstack(*blocks)*us
            constraints.append(Matrix.hstack(*L).T*Z)
    C = Matrix.vstack(*constraints) if constraints else zeros(0, n)
    N = [A**6-eye(n) for A in mons]
    assert all(X*X*X == zeros(n) for X in N)
    D = Matrix.vstack(C, *N)
    while True:
        rank = D.rank()
        if rank == n:
            return 0
        U = D.rref()[0][:rank, :]
        D = Matrix.vstack(U, *[U*A for A in mons])
        if D.rank() == rank:
            assert rank % 2 == 0
            return (n-rank)//2



for i, (indices, paths, exps) in zip([14,17,12], cases):
    z, u = paths[-1]
    half = len(u)//2
    other = [-x if j not in (half-1,half) else x for j,x in enumerate(u)]
    for connector in [u,other]:
        pp = paths[:-1] + [(z, connector)]
        for j in range(3):
            rank = family(indices, pp, exps, j)
            print(i, j, rank)
            assert not rank
