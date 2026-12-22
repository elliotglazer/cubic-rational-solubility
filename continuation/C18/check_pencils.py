"""Exhaustive small-field checks for pencils.md and opposite-exponent.md."""
from itertools import product, permutations, combinations
from math import prod
from check_linear_charts import rank


def dim(points, a, b, p):
    def cubic(h):
        terms = [1]
        for i,j in points:
            if (a*i+b*j) % 3 == h:
                r = points[i,j]
                terms = [(s-r*t)%p for s,t in zip([0]+terms,terms+[0])]
        return terms
    return rank([cubic(i) for i in range(3)], p)


def test_tangent(p):
    by_product = {}
    for triple in combinations(range(1,p), 3):
        if not sum(triple)%p:
            by_product.setdefault(prod(triple)%p, []).append(triple)
    count = 0
    for triples in by_product.values():
        for x,y in product(triples, repeat=2):
            array = {(i,j):x[i]*pow(y[j], -1, p)%p for i,j in product(range(3), repeat=2)}
            if len(set(array.values())) != 9:
                continue
            assert [dim(array,a,b,p) for a,b in ((1,0),(0,1),(1,1),(1,2))] == [2,2,3,3]
            count += 1
    return count


def test_labels():
    G = list(product(range(3),repeat=2))
    vec = lambda f: [f(x,y)%3 for x,y in G]
    one = vec(lambda x,y: 1)
    X = vec(lambda x,y: x)
    Y = vec(lambda x,y: y)
    low = [one,X,Y,vec(lambda x,y:x*x),vec(lambda x,y:x*y),vec(lambda x,y:y*y)]
    assert rank(low,3)==6
    assert all(sum(a*b for a,b in zip(u,v))%3==0
               for u in low for v in low[:3])
    squares = []
    for a,b,c in product(range(3), repeat=3):
        form = [[2*a,b],[b,2*c]]
        if rank(form,3)==1:
            x,y = next(row for row in form if any(h%3 for h in row))
            coeff = [a,b,c]
            assert rank([coeff,[x*x,2*x*y,y*y]],3)==1
            squares.append((coeff,(x,y)))
    assert len(squares)==8
    count=0
    for triple in permutations(squares,3):
        if rank([s[0] for s in triple],3)!=3:
            continue
        count += 1
        for (_, (a,b)), (_, (c,d)) in combinations(triple,2):
            assert (a*d-b*c)%3
    assert count==192
    print(count, 'ordered quadratic bases with rank-one columns')


if __name__=='__main__':
    test_labels()
    for p in (19,31,37,43,67,73):
        print(p, test_tangent(p), 'normalized tangent arrays')
