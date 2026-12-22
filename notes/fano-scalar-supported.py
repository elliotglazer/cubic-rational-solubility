"""Finite monodromy part for all twists supported on the four u labels.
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


z0, z1 = [1,1],[2,2]
paths = [(z0,z0,0),(z1,z1,1)]

def family(j):
    M = [omega(j[0])*mer(1), omega(j[1])*mer(2), omega(j[2])*mer(3)]
    uq, us = quotient(Matrix.vstack(*[A-eye(6) for A in M]))
    assert us.cols == 12
    mons = []
    for zw, uw, winding in paths:
        G = omega(0*winding)*zm(zw)
        T, X = braid(M, uw)
        assert all(G*A == B*G for A, B in zip(T, M))
        mons.append(uq*diag(*([G]*3))*X*us)
    constraints = []
    prod, blocks = eye(6), []
    for i, A in enumerate(M):
        blocks.append(prod)
        prod = prod*A
    for i, A in enumerate(M + [prod]):
        L = (A-eye(6)).T.nullspace()
        if L:
            Z = us[6*i:6*(i+1), :] if i < 3 else Matrix.hstack(*blocks)*us
            constraints.append(Matrix.hstack(*L).T*Z)
    C = Matrix.vstack(*constraints) if constraints else zeros(0, 12)
    return mons, C


assert Matrix.vstack(*[mer(i)**3-eye(6) for i in [1, 2, 3]]).rank() == 6

from itertools import product
for j in product([0,1,2],repeat=3):
    mons, C = family(j)
    N = [A**3-eye(12) for A in mons]
    assert all(X*X == zeros(12) for X in N)
    D = Matrix.vstack(C, *N)
    dims = [12-C.rank()]
    while True:
        r = D.rank()
        dims.append(12-r)
        U = D.rref()[0][:r, :]
        D = Matrix.vstack(U, *[U*A for A in mons])
        if D.rank() == r:
            break
    assert all(d % 2 == 0 for d in dims)
    print("exponents (0,h,1)", j, "upper bounds", [d//2 for d in dims])
    assert dims[-1] == (6 if j == (1, 1, 1) else 0)

