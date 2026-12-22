"""Exact small polynomials for the degree-three section calculation."""
from collections import Counter


class Polynomial(dict):
    def __init__(self, a):
        if type(a) == int:
            a = {'': a}
        elif type(a) == str:
            a = {a: 1}
        super().__init__({k:v for k,v in a.items() if v})

    def __add__(self, other):
        ans = Counter(self)
        ans.update(Polynomial(other))
        return Polynomial(ans)

    __radd__ = __add__

    def __neg__(self):
        return Polynomial({k:-v for k,v in self.items()})

    def __sub__(self, other):
        return self + (-other)

    def __rsub__(self, other):
        return (-self) + other

    def __mul__(self, other):
        ans = Counter()
        for a,u in self.items():
            for b,v in Polynomial(other).items():
                ans[''.join(sorted(a+b))] += u*v
        return Polynomial(ans)

    __rmul__ = __mul__

    def __pow__(self, n):
        result = Polynomial(1)
        for _ in range(n):
            result *= self
        return result


A,B,C,t,x,z = map(Polynomial, 'ABCtxz')
a,b,c,d,e = -3,-6*t,9*t**2-6*(A+B),6*t*(A+B)-12*C,(A-B)**2+12*t*C
L,Q,M = 3*(x-t),-3*x**2+3*t*x+A-B,x**3+B*x+C
assert z**3+(x-z)**3+3*t*z*(x-z)+A*z+B*(x-z)+C == L*z**2+Q*z+M
assert Q**2-4*L*M == a*x**4+b*x**3+c*x**2+d*x+e
I = 12*a*e - 3*b*d+c**2
J = 72*a*c*e+9*b*c*d-27*a*d**2-27*b**2*e-2*c**3
assert I == 9*(16*A*B-72*t*C+9*t**4)
for X,r in ((I,1),(J,0)):
    for m in X:
        assert (m.count('A')+m.count('t')) % 3 == r
        assert (m.count('B')+m.count('t')) % 3 == r
        assert X[m] == X[''.join(sorted(m.translate(str.maketrans('AB','BA'))))]
print("Quartic I =",I)
print("Quartic J =",J)

from itertools import combinations, combinations_with_replacement, permutations


def deriv(f, var):
    return Polynomial({m.replace(var, "", 1): c*m.count(var)
                       for m,c in f.items() if var in m})


def det(matrix):
    n = len(matrix)
    ans = Polynomial(0)
    for p in permutations(range(n)):
        term = Polynomial((-1)**sum(p[i]>p[j] for i in range(n) for j in range(i+1,n)))
        for i,j in enumerate(p):
            term *= matrix[i][j]
        ans += term
    return ans


def full_ideal_test(forms, prime, degree):
    basis = ["".join(t) for t in combinations_with_replacement("STXY",degree)]
    cols = {m:i for i,m in enumerate(basis)}
    pivots = {}
    for f in forms:
        if not f:
            continue
        deg = len(next(iter(f)))
        assert all(len(m) == deg for m in f)
        for factors in combinations_with_replacement("STXY",degree-deg):
            row = {cols["".join(sorted(m+"".join(factors)))]:c % prime for m,c in f.items() if c % prime}
            while row:
                i = min(row)
                if i not in pivots:
                    factor = pow(row[i], -1, prime)
                    pivots[i] = {j:(factor*c) % prime for j,c in row.items()}
                    break
                factor = row[i]
                for j,c in pivots[i].items():
                    v = (row.get(j,0)-factor*c) % prime
                    if v:
                        row[j] = v
                    else:
                        row.pop(j, None)
    return len(pivots), len(cols)


def example(d, coeffs, prime):
    S,T,X,Y = map(Polynomial, "STXY")
    i,j,k = coeffs
    B = i*S**2+j*S*T+k*T**2
    F = d**2*X**3+Y**3+d*T**3-3*d*T*X*Y+d*(Y-S)*(B+9*T*X)
    H = [[deriv(deriv(F,x),y) for x in "STXY"] for y in "STXY"]
    triples = list(combinations(range(4),3))
    minors = [det([[H[i][j] for i in I] for j in J]) for I in triples for J in triples if I<=J]
    for degree in (4,5,6,7):
        rank, ncols = full_ideal_test([F]+minors, prime, degree)
        if rank == ncols:
            print("No Eckardt point for d =", d, "B =", coeffs,
                  "by rank", rank, "in degree", degree, "modulo", prime)
            break
    else:
        print("No certificate", d, coeffs, prime, rank, ncols)
    for degree in (4,5,6):
        rank,ncols = full_ideal_test([deriv(F,x) for x in "STXY"], prime, degree)
        if rank == ncols:
            print("Smoothness by rank", rank, "in degree", degree, "modulo", prime)
            break
    else:
        print("No smoothness certificate",d,coeffs,prime,rank,ncols)


if __name__ == "__main__":
    example(2,(1,1,1),101)

    example(3,(1,1,0),101)
    assert all((t**3-t-1) % 3 for t in range(3))
