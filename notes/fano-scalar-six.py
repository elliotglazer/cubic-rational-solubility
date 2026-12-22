"""Common rank obstruction with six marked and unmarked support points.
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


from itertools import product


def family(j, mode):
    if mode == "P":
        M = [omega(j[0]), omega(j[1])*mer(1), omega(j[2])*mer(2),
             omega(j[3]), omega(j[4])*mer(3)]
        m = 6
    else:
        M = [w**n for n in j]
        m = 2
    uq, us = quotient(Matrix.vstack(*[A-eye(m) for A in M]))
    n = us.cols
    assert n == 4*m
    mons = []
    for zw, uw, winding in paths:
        G = zm(zw) if mode == "P" else eye(2)
        T, X = braid(M, uw)
        assert all(G*A == B*G for A, B in zip(T, M))
        mons.append(uq*diag(*([G]*5))*X*us)
    constraints = []
    prod, blocks = eye(m), []
    for i, A in enumerate(M):
        blocks.append(prod)
        prod = prod*A
    for i, A in enumerate(M + [prod]):
        L = (A-eye(m)).T.nullspace()
        if L:
            Z = us[m*i:m*(i+1), :] if i < 5 else Matrix.hstack(*blocks)*us
            constraints.append(Matrix.hstack(*L).T*Z)
    C = Matrix.vstack(*constraints) if constraints else zeros(0, n)
    N = [A**3-eye(n) for A in mons]
    assert all(X*X == zeros(n) for X in N)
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


def digits(iterable):
    return ''.join(str(i % 3) for i in iterable)


nonzero = {}
for j in product(range(3), repeat=5):
    if j[0] == j[3] == 0:
        continue
    rank = family(j, "P")
    if rank:
        nonzero[digits(j)] = rank
print("Picard upper bounds", nonzero)
assert nonzero == {"10000":1, "00010":1, "11110":3, "20020":2, "10011":3, "12212":4}
for j in nonzero:
    T = [(int(a)-int(b)) % 3 for a, b in zip("01101", j)]
    for chi in ["01102", "01201", "01202"]:
        dims = []
        for k in range(3):
            tj = [(a+k*int(b)) % 3 for a,b in zip(T,chi)]
            dim = family(tj, "E")
            raised = tj + [-sum(tj)]
            hol = sum((-i) % 3 for i in raised)//3 - 1
            dims.append((digits(tj), dim, hol))
        print("P", j, "T", digits(T), "s", chi, "bounds", dims)
