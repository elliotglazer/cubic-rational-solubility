"""Finite simultaneous tests of ordinary.md §§3–5, scalar-audit.md §4.
No arithmetic existence, fourth tests or distribution inputs are inferred.
"""
from random import Random
from check import rank, null, linear, dot
from check_branch import combine, neg, solve


def witness(independent_b, independent_nu, old, seed):
    # C = coupled ordinary. O = original defect. Z = missing f donor.
    # Y is the direct site with y outside T. F are additional direct sites.
    slopes = [0, 1, 2 if independent_nu else 1, 0, 0, 1, 1]
    bvalues = [0] * len(slopes)
    if independent_b:
        bvalues = ([0, 0, 1, 0, 0, 0, 0] if independent_nu
                   else [0, -1, 1, 0, 0, 1, 1])
    m = len(slopes)
    sites = ['C'] * m + ['O'] * old + ['Z', 'Y'] + ['F'] * 15
    n = 2 * len(sites)
    zero = [0] * n

    def coord(i, u, t, dual=False):
        x = zero.copy()
        x[2*i:2*i+2] = [t % 3, -u % 3] if dual else [u % 3, t % 3]
        return x

    def A(i, u, t):
        return coord(i, u, t)
    def O(i, u, t):
        return coord(i, u, t, True)

    alpha, beta, gamma, tau, sigma, y, b, nu, cf, cg = [
        zero.copy() for _ in range(10)]
    D, E, G, L, P, fresh, defect = [], [], [], [], [], [], []
    for i, kind in enumerate(sites):
        t = O(i, 0, 1)
        a = A(i, 0, 1)
        D.append(a)
        if kind == 'C':
            r = slopes[i]
            B = bvalues[i]
            s = r-B
            q = r*r - B*B + (s if not independent_b else 0)
            alpha = linear(alpha, a)
            beta = linear(beta, a, r)
            cf = linear(cf, t, -r)
            if i in (3, 4):
                j = 1 if i == 3 else -1
                gamma = linear(gamma, a, j)
                cg = linear(cg, t, -j)
            tau = linear(tau, t)
            sigma = linear(sigma, t)
            y = linear(y, t, s)
            b = linear(b, t, B)
            nu = linear(nu, t, q)
            G.append(t)
            P.append(O(i, 1, 0) + A(i, 1, 0) + zero)
            L += [neg(t) + a + zero, zero + zero + a]
        else:
            if kind in ('Y', 'F'):
                tau = linear(tau, t)
                e = O(i, 1, 1)
                sigma = linear(sigma, e)
                if kind == 'Y':
                    y = linear(y, t)
                else:
                    j = len(fresh)
                    fresh.append(i)
                    if j in (0, 1):
                        gamma = linear(gamma, a, 1 if not j else -1)
                    if j == 2:
                        nu = linear(nu, e)
                    if independent_b and j in (3, 4):
                        b = linear(b, O(i, 1, 0))
            else:
                e = t
                defect.append(i)
            E.append(e)
            G.append(e)
            L += [e + zero + zero, zero + zero + a]
            if kind == 'O':
                P.append(zero + A(i, 1, 0) + zero)
            elif kind != 'Z':
                L += [zero + a + zero]
    L += P
    R = [alpha, beta, gamma]
    assert rank(E + [sigma, cf, cg, nu]) == len(E)+3+int(independent_nu)
    if not independent_nu:
        nu = zero
    ann = [tau, sigma, y] + ([b] if independent_b else []) + (
        [nu] if independent_nu else [])
    assert rank(ann) == len(ann)
    assert all(not dot(v, e) for v in R for e in ann)
    assert all(not dot(v, e) for v in R[:2] for e in G)
    # Prescribe the missing f entries of the section on P0. Old missing
    # entries are their own columns, the last one uses a paired difference.
    f1 = zero + tau + zero
    f2 = zero + y + zero
    rows = [[dot(v, u) for u in P] for v in [f1, f2]]
    assert rank(rows) == 2
    pairs = [[int(i == j) for i in range(len(P))] for j in range(m, m+old)]
    pairs += [[int(i == 5) - int(i == 6) for i in range(len(P))]]
    K = [combine(c, P)[:n] for c in null(rows + pairs, len(P))]
    assert len(K) == m-3
    u = int(any(dot(beta, v) for v in K))
    assert u == int(independent_b)
    if u:
        k = next(i for i, v in enumerate(K) if dot(beta, v))
        K[0], K[k] = K[k], K[0]
    # Beta and the further duals cut K. Two more tests cut f beta, f gamma.
    tests = []
    for j in range(m-1-u):
        private = [O(i, 0, 1) for i in fresh[7:7+m-1-u]]
        restrictions = ann + private
        rhs = [0]*len(ann) + [int(k == j) for k in range(len(private))]
        if j < 2:
            restrictions += E + [cf, cg]
            rhs += [0]*len(E) + [int(j == 0), int(j == 1)]
        else:
            restrictions += G + K
            rhs += [0]*len(G) + [int(k == j-2+u) for k in range(len(K))]
        tests.append(solve(restrictions, rhs, n))
    if u:
        private_u = linear(A(fresh[5], 1, 1), A(fresh[6], 1, 1), -1)
        tests.append(private_u)
        W0 = private_u + zero + zero
    else:
        W0 = beta + y + zero
    Y = [alpha, beta] + tests
    assert len(Y) == m+1
    assert rank(Y + D) == len(D) + len(Y) - 2
    assert all(not dot(v,e) for v in Y for e in ann + E)
    assert rank([[dot(v,x) for x in K] for v in Y[1:2]+tests[2:]]) == len(K)
    assert rank([[dot(v,x) for x in [cf,cg]] for v in Y]) == 2
    basis_P0 = null(rows, len(P))
    # Fix the W (= U/D) inputs of all f sections exactly, with the indicated
    # prescribed D (= ramified) components on old and new f deficits.
    lifted = []
    random = Random(seed)
    for c in basis_P0:
        x = combine(c, P)[n:2*n]
        forced = [dot(c, pair) for pair in pairs]
        for i,t in zip(defect, forced):
            x = linear(x, A(i,0,1),t)
        assert all(not dot(x,v) for v in [tau,y,sigma])
        # Solve remaining b,nu via D values on supplementary terms.
        free = [A(i,0,1) for i in fresh]
        constraints = [[dot(v,f) for f in free] for v in ann]
        change = solve(constraints, [-dot(v,x) for v in ann], len(free))
        x = linear(x, combine(change, free))
        lifted.append(x)
    assert rank(D + Y + lifted) == len(D) + len(Y)-2 + len(lifted)
    # Let the old section have random remaining D values satisfying all constraints.
    freeD = [v for i,v in enumerate(D) if i not in defect]
    freeD = [combine(c, freeD) for c in null(
        [[dot(v,x) for x in freeD] for v in ann], len(freeD))]
    potential = null(ann, n)
    def sample(rows):
        return combine([random.randrange(3) for _ in rows], rows)
    for attempt in range(500):
        H = R + tests + [linear(x,sample(freeD)) for x in lifted]
        H += [sample(potential) for _ in range(n//2+1-len(H))]
        if rank(H) != len(H) or rank(H+D) != n-2:
            continue
        J = null(H,n)
        if rank(J+E) == len(J)+len(E):
            break
    else:
        raise AssertionError("No simultaneous section")
    assert rank(null(J+E,n) + Y) == len(Y)
    B = ([v+zero+zero for v in J] + [zero+v+zero for v in H]
         + [zero+zero+v for v in H])
    wanted_B = [sigma+neg(alpha)+zero] + [zero+zero+v for v in R]
    wanted_A = [neg(alpha)+neg(tau)+zero, zero+zero+neg(tau),
                zero+zero+y, W0]
    assert rank(B + wanted_B) == len(B)
    assert rank(L + wanted_B) == len(L)
    assert all(not dot(v,t) for v in wanted_A for t in L+B)
    assert rank(wanted_A) == rank(wanted_B) == 4
    assert rank(B+L) == 3*n - 4
    assert len(B)+len(L) == 3*n
    return len(Y), len(defect), attempt+1


if __name__ == "__main__":
    examples = [witness(b, nu, old, seed)
                for b in (False,True) for nu in (False,True)
                for old in (0,1,3) for seed in (7,23)]
    print(len(examples), "simultaneous ordinary sections, max (Y, z, attempts) =",
          tuple(map(max, zip(*examples))))
