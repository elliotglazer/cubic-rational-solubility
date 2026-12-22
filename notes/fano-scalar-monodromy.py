"""Finite monodromy part in the scalar Picard calculation.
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


z0, z1, zh = [1]*4, [2, 2], [1, 1]
u0, u1, uh = [1, 2, 3]*4 + [2, 2], [3, 4]*3, [1, 2, 3, 1, 2, 1, 2]
paths = [(z0, u0, 0), (z1, u1, 1),
         (zh+z1+rev(zh), uh+u1+rev(uh), 1)]


def family(j):
    M = [omega(-1), omega(j)*mer(1), omega(-j)*mer(2),
         omega(-1), omega(-j)*mer(3)]
    uq, us = quotient(Matrix.vstack(*[A-eye(6) for A in M]))
    assert us.cols == 24
    mons = []
    for zw, uw, winding in paths:
        G = omega((j-1)*winding)*zm(zw)
        T, X = braid(M, uw)
        assert all(G*A == B*G for A, B in zip(T, M))
        mons.append(uq*diag(*([G]*5))*X*us)
    constraints = []
    prod, blocks = eye(6), []
    for i, A in enumerate(M):
        blocks.append(prod)
        prod = prod*A
    for i, A in enumerate(M + [prod]):
        L = (A-eye(6)).T.nullspace()
        if L:
            Z = us[6*i:6*(i+1), :] if i < 5 else Matrix.hstack(*blocks)*us
            constraints.append(Matrix.hstack(*L).T*Z)
    C = Matrix.vstack(*constraints) if constraints else zeros(0, 24)
    return mons, C


for j in [0, 1, -1]:
    mons, C = family(j)
    N = [A**3-eye(24) for A in mons]
    assert all(X*X == zeros(24) for X in N)
    D = Matrix.vstack(C, *N)
    dims = [24-C.rank()]
    while True:
        r = D.rank()
        dims.append(24-r)
        U = D.rref()[0][:r, :]
        D = Matrix.vstack(U, *[U*A for A in mons])
        if D.rank() == r:
            break
    assert all(d % 2 == 0 for d in dims)
    print("s-exponent", j, "upper bounds", [d//2 for d in dims])
    assert dims[-1] == (4 if j == 0 else 0)
