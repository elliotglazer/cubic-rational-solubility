"""Split tangent examples and rank of the four branch partitions."""
from itertools import product, permutations
from math import prod
from check_linear_charts import rank


def determinant(matrix):
    def inv(perm):
        return sum(a>b for i,a in enumerate(perm) for b in perm[i+1:])
    return sum((-1)**inv(perm)*prod(matrix[i][j] for i,j in enumerate(perm))
               for perm in permutations(range(len(matrix))))


def test(p, P):
    root = next(x for x in range(2,p) if pow(x,3,p)==1)
    def basis(v, i, e):
        out = [0,0,0]
        for j, sign in [(i,1), (2,-1)]:
            k = (j+e) % 3
            out[j] += sign*v[k]**2
            out[k] += sign*2*v[j]*v[k]
        return out
    def gradients(v):
        return [basis(v,i,e) for e in (1,-1) for i in (0,1)]
    a = gradients(P)
    coeff = [(-1)**i*determinant(a[:i]+a[i+1:]) % p for i in range(4)]
    if not any(coeff):
        return

    def gradient(v):
        return [sum(c*z for c,z in zip(coeff,b)) % p
                for b in zip(*gradients(v))]
    def dot(v,w):
        return sum(x*y for x,y in zip(v,w)) % p
    def line(v,i,j):
        return (v[(i+1)%3]-pow(root,j,p)*v[(i+2)%3])%p
    assert gradient(P)==[0,0,0]
    coords = list(product(range(3),repeat=2))
    if any(not line(P,i,j) for i,j in coords):
        return
    lines = {ij:[] for ij in coords}
    node = []
    for t in range(p+1):
        v = (0,1,t) if t<p else (0,0,1)
        g = gradient(v)
        A, B = dot(g,P), dot(g,v)*pow(3,-1,p) % p
        x = tuple((B*y-A*z) % p for y,z in zip(P,v))
        if not any(x):
            return
        assert dot(gradient(x),x)==0
        if A==0:
            node.append(t)
        for i,j in coords:
            if not line(x,i,j):
                lines[i,j].append(t)
    if len(node)!=2 or any(len(x)!=3 for x in lines.values()):
        return
    R = [set.intersection(*(set(lines[i,j]) for j in range(3))) for i in range(3)]
    C = [set.intersection(*(set(lines[i,j]) for i in range(3))) for j in range(3)]
    if any(len(s)!=1 for s in R+C):
        return
    residual = {(i,j):set(lines[i,j])-R[i]-C[j] for i,j in coords}
    if len(set.union(*R,*C,*residual.values())) != 15:
        return
    rr = {ij:next(iter(v)) for ij,v in residual.items()}

    def cubic(T):
        poly = [1]
        for t in T:
            x,y = (-t,1) if t < p else (1,0)
            poly = [(x*u+y*v)%p for u,v in zip(poly+[0],[0]+poly)]
        return poly
    dims = []
    for a,b in ((1,0),(0,1),(1,1),(1,-1)):
        mat = [cubic([rr[i,j] for i,j in coords if (a*i+b*j)%3==t])
               for t in range(3)]
        dims.append(rank(mat,p))
    return root, coeff, node, R, C, [rr[ij] for ij in coords], dims


if __name__=='__main__':
    for p in (37,43,67,73):
        for b,c in product(range(2,14), repeat=2):
            P = (1,b,c)
            data = test(p,P)
            if data and data[-1] == [3,3,2,2]:
                if p==37:
                    assert P==(1,2,9)
                    assert data==(10,[34,3,6,11],[5,27],[{23},{0},{37}],
                                  [{8},{17},{16}],[13,35,28,26,24,21,4,3,19],
                                  [3,3,2,2])
                print(p,P,data)
                break
        else:
            raise AssertionError(f"No tangent section found at {p}")
