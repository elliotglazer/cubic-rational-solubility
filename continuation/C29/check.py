"""Finite checks for C29.  Python 3 only. The scalar cube table is shared
with the project; the other tests are standalone. Run here with python3 check.py.
"""
from itertools import combinations, product
from pathlib import Path


def reference_curve():
    points = [(x, y) for x, y in product(range(7), repeat=2)
              if (y*y+y-x**3) % 7 == 0]
    assert len(points)+1 == 9
    assert all(x == 0 or x**3 % 7 == 6 for x, y in points)
    # a+b lambda, a^2+3 b^2=7, trace=2a=-1, written with denominator 2.
    eis = [(a, b) for a, b in product(range(-6,7),repeat=2)
           if (a+b)%2 == 0 and a*a+3*b*b == 28 and a == -1]
    assert eis == [(-1, -3), (-1, 3)]
    print('E0(F7) order 9, twice Frobenius', eis)


def root_changes():
    e, f, g = (1, 1, -1, -1), (1, -1, 1, -1), (1, -1, -1, 1)
    edges = tuple(combinations(range(4), 2))
    assert all(sum(u*v for u,v in zip(x,y)) % 3 == int(x==y)
               for x in (e,f,g) for y in (e,f,g))
    for n in product(range(3),repeat=6):
        def lap(x):
            return sum((g[i]-g[j])*(x[i]-x[j])*d
                       for d,(i,j) in zip(n,edges))%3
        assert lap(e) == (n[1]-n[4]) % 3
        assert lap(f) == (n[0]-n[5]) % 3
    print('coherent root changes', 3**len(edges))


def pointed_centres():
    totals=[]
    for a,b in product(range(3),repeat=2):
        fixed=0
        for d1,d2,m,p1,p2 in product(range(3),repeat=5):
            change = (a*m+a*a*p1-b*p2+a*b, b*p1+a, -a*p1+b, 0, -a)
            fixed += not any(x%3 for x in change)
        assert fixed == (243 if a==b==0 else 0)
        totals.append(fixed)
    print('affine fixed-centre counts', totals)


def wild_intersections():
    # Reuse only the arithmetic definitions from the snapshot and no
    # assertions about the predicted coefficient ranges.
    source=(Path(__file__).resolve().parents[2] /
            'checks/scalar-plane.py')
    kernel=source.read_text().split('make_K_zero=make(1)[Z]')[0]
    basis={}
    exec(compile(kernel,str(source),'exec'),basis)
    make,span,act,neg,add,z=(basis[n] for n in ('make','span','act','neg','add','Z'))
    u=(0,0,0,0,0,1)
    for dim in (1,2):
        D={c:span(b) for c,b in make(dim).items()}
        assert len(D)==3**(2+2*dim)
        assert all(u in d for c,d in D.items() if c[0]==0)
        if dim==1:
            assert D[u]&D[neg(u)]==span([u])
            assert all(act(w)==neg(w) for w in D[z])
        for j in range(3):
            h=(0,1,0,1,0,j)
            both={c for c in D if h in D[c] and h in D[neg(c)]
                  and (dim==1 or any(act(c,s)==c for s in (-1,1)))}
            candidates=both-span([h])
            assert len(candidates)==(4 if dim==1 else 2)
            assert all(D[c]==D[neg(c)] for c in both)
            for c in candidates:
                assert D[add(c,h)]&D[add(c,h,-1)]==span([u])
        print('wild scalar tables',len(D),'classes, ramified h cases',3,
              'surviving coefficients per h',len(candidates))


def rank_one():
    # Third test / fourth test independence and the unramified local
    # eta(Q) choice, using the residual units as integers modulo 3.
    units=(1,2)
    n=0
    for e,f,g,k,b,t in product(units,repeat=6):
        assert (e*e+f*f+g*g)%3==0
        y=(-e*b*f)%3
        assert y and (e*b+f*y)%3==0
        pairs={((b*k*g*g*u*t)%3, (b*k*g*(f*u+g*v)*t)%3)
               for u,v in product(range(3),repeat=2)}
        assert len(pairs)==9
        n+=1
    print('rank-one residual maps',n,'of rank two')


if __name__=='__main__':
    reference_curve()
    root_changes()
    pointed_centres()
    rank_one()
    wild_intersections()
