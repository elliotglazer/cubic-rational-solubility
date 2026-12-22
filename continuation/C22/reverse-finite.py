"""Check the reverse donor example in reverse-finite.md, using a symplectic basis."""
from itertools import product

orders={"YA": (3,)*2, "YB": (3,)*8, "JA": (3,)*4, "JB": (9,9,3,3,3,3)}
signs={k:(1,)*(len(x)//2) for k,x in orders.items()}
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


def lam(key,vec):
    if key=='YA':
        a,b=vec
        out=(0,0,0,0,0,a,0,0)
    elif key=='YB':
        c1,c2,d1,d2,t,F,q,R=vec
        out=(0,t)
    elif key=='JA':
        a,b,e,h=vec
        out=(-3*e,-3*h,0,-b,0,0)
    else:
        d1,d2,t,F,q,R=vec
        out=(t,0,d1,d2)
    return reduce_in(opp(key),out)

def opp(key):
    return key[0]+('A' if key[1]=='B' else 'B')

def fg(key,vec):
    if key=='YA':
        a,b=vec
        out=(0,-a,0,0)
    elif key=='YB':
        c1,c2,d1,d2,t,F,q,R=vec
        out=(3*d1,3*d2,0,F,0,R)
    elif key=='JA':
        a,b,e,h=vec
        out=(0,a)
    else:
        d1,d2,t,F,q,R=vec
        out=(0,0,d1,d2,t,0,q,0)
    return reduce_in(other(key),out)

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

    if key=='JA':
        assert fi=={(0,c) for c in range(3)}
    if key=='JB':
        assert fi=={(0,0,0,0,0,0,c,0) for c in range(3)}
    if key=='YB':
        assert {p for p in product(range(3),repeat=8) if not any(fg(key,p))} == {
            (s,t,0,0,x,0,y,0) for s,t,x,y in product(range(3), repeat=4)}
print('Reverse finite model verified')
