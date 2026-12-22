"""Exhaustive linear-algebra checks for all-exponents.md §§3–4."""
from itertools import combinations, product
from check_linear_charts import rank, transpose


def compose(*matrices):
    out = matrices[0]
    for matrix in matrices[1:]:
        out = [[sum(a*b for a,b in zip(row,col))%3 for col in transpose(matrix)]
               for row in out]
    return out


G = list(product(range(3),repeat=2))
values = [[x*x,x*y,y*y] for x,y in G]
P = [[-v%3 for v in row] for row in compose(transpose(values),values)]
assert P == [[0,0,2],[0,2,0],[2,0,0]]
assert compose(P,P)==[[1,0,0],[0,1,0],[0,0,1]]


def derivative(v):
    x,y = v
    return [[2*x%3,y,0],[0,x,2*y%3]]


def first_digit():
    count = 0
    for v in G[1:]:
        J = derivative(v)
        for c in (1,2):
            A = [[0,c],[-c,0]]
            B = compose(P,transpose(J),transpose(A))
            assert compose(transpose(B),P) == compose(A,J)
            assert rank(compose(J,B,J),3)==1
            count += 1
    print(count,'nonzero alternating and translation pairs')


def eigenlines():
    for vector in product(range(3),repeat=5):
        if next((x for x in vector if x),0)!=1:
            continue
        n,q = vector[:2],vector[2:]
        def valid(v,s):
            return compose(derivative(v),transpose([q]))==[[s*x%3] for x in n]
        options = [tuple(s for s in range(3) if valid(v,s)) for v in G]
        if all(options):
            assert all(len(o)==1 for o in options)
            yield vector,tuple(o[0] for o in options)


def final_digit():
    columns = list(eigenlines())
    assert len(columns)==12
    bases = [B for B in combinations(range(len(columns)),5)
             if rank([columns[i][0] for i in B],3)==5]
    assert bases
    for a,b,c in product(range(3),repeat=3):
        gram = [[a,b,0,0,0],[b,c,0,0,0]]+[[0,0]+row for row in P]
        failures = set()
        for i,j in combinations(range(len(columns)),2):
            v,r = columns[i]
            w,s = columns[j]
            if r!=s and compose([v],gram,transpose([w]))[0][0]:
                failures.add((i,j))
        assert all(any(ij in failures for ij in combinations(B,2)) for B in bases)
    print(len(columns),'eigenlines,',len(bases),'candidate bases, 27 symmetric forms')


if __name__=='__main__':
    first_digit()
    final_digit()
