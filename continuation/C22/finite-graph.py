"""Verify the finite presentation in finite-graph.md on generators, modulo nine."""
from itertools import product

orders = {
    'YA': (9, 9),
    'YB': (9, 9, 3, 3, 3, 3, 3, 3),
    'JA': (3, 3, 3, 3),
    'JB': (9, 9, 3, 3, 3, 3),
}
signs = {'YA': (1,), 'YB': (-1, 1, -1, -1), 'JA': (1, 1), 'JB': (1, 1, 1)}

def basis(key):
    return [tuple(int(i == j) for i in range(len(orders[key]))) for j in range(len(orders[key]))]

def reduce_in(key, a):
    assert len(a) == len(orders[key])
    return tuple(x % n for x,n in zip(a, orders[key]))

def pair(key, a, b):
    val = 0
    for i,s in enumerate(signs[key]):
        val += s*(9//orders[key][2*i])*(a[2*i]*b[2*i+1]-a[2*i+1]*b[2*i])
    return val % 9

def lam(key, vec):
    if key == 'YA':
        a,b = vec
        out = (a,-3*b,0,0,0,0,0,0)
    elif key == 'YB':
        a,b,*_ = vec
        out = (-3*a,b)
    elif key == 'JA':
        a,b,c,d = vec
        out = (3*a,3*b,0,-d,0,0)
    elif key == 'JB':
        a,b,c,d,e,f = vec
        out = (-a,-b,c,0)
    return reduce_in(opp(key), out)

def opp(key):
    return key[0]+('A' if key[1]=='B' else 'B')

def fg(key, vec):
    if key == 'JA':
        a,b,c,d = vec
        out = (3*a,3*b)
    elif key == 'JB':
        a,b,c,d,e,f = vec
        out = (a,-3*b,a,e,c,0,-a,-e)
    elif key == 'YA':
        a,b = vec
        out = (a,b,0,0)
    elif key == 'YB':
        a,b,p,q,u,v,x,z = vec
        out = (3*a,-b+3*(q+z),0,-v,0,-p-x)
    return reduce_in(other(key), out)

def other(key):
    return ('Y' if key[0]=='J' else 'J')+key[1]

def mul(x, t):
    return tuple(t*a for a in x)

for key in orders:
    for i,u in enumerate(basis(key)):
        n = orders[key][i]
        assert not any(lam(key,mul(u,n)))
        assert not any(fg(key,mul(u,n)))
        assert lam(opp(key),lam(key,u)) == reduce_in(key,mul(u,-3))
        assert fg(other(key),fg(key,u)) == reduce_in(key,mul(u,3))
        assert lam(other(key),fg(key,u)) == fg(opp(key),lam(key,u))
        for v in basis(opp(key)):
            assert (pair(opp(key),lam(key,u),v)+pair(key,u,lam(opp(key),v)))%9 == 0
        for v in basis(other(key)):
            assert (pair(other(key),fg(key,u),v)-pair(key,u,fg(other(key),v)))%9 == 0
    points = product(*[range(n) for n in orders[key]])
    first = [x for x in points if not any(lam(key,x))]
    fi = set(fg(key,x) for x in first)
    print(key,'first',len(first),'first image',len(fi))
    if key == 'JB':
        assert fi == {(3*a,0,0,b,0,0,0,(-b)%3) for a,b in product(range(3), repeat=2)}
    if key == 'JA':
        assert len(fi)==1
e1,e2,p,q,u,v,x,z = basis('YB')
P3=mul(e1,-1)
V2=(0,3,0,1,0,0,0,0)
assert not any(fg('YB',V2))
assert not any(fg('YA',lam('YB',P3)))
assert pair('YB',V2,p)!=0 and pair('YB',V2,q)==0
assert all(pair('YB',P3,t)==0 for t in (p,q,mul(e1,3)))
assert fg('YB',u)==(0,)*6
assert fg('YB',x)==fg('YB',p)
assert fg('YB',z)==fg('YB',q)
assert any(fg('YB',P3))
assert reduce_in('YB',mul(fg('JB',fg('YB',P3)),-1))==lam('YA',lam('YB',P3))
print('all generator and graph tests passed')
