"""Finite checks for paired-plane.tex §§1 and 3. No third-party modules."""
from itertools import product
from math import prod


def group_check():
    group = list(product((1,-1),range(3),range(3),range(3)))
    def mul(g,h):
        e,y,d,c=g
        r,x,b,t=h
        return (e*r,(y+e*x)%3,(d+b)%3,(c+e*t+e*d*x)%3)
    def image(g,i):
        e,y,d,c=g
        return ((y+e*i)%3,(c+e*i*d)%3)
    for g,h in product(group,repeat=2):
        for i in range(3):
            j,a=image(h,i)
            k,b=image(g,j)
            assert image(mul(g,h),i)==(k,(b+g[0]*a)%3)
    print(len(group)**2,'semilinear compositions')
    return group


def check(prime,group,all_signs=False):
    p=prime
    z=next(x for x in range(2,p) if x**3%p==1)
    def data(v,e=1):
        t=pow(z,e,p)
        lam=(t**2-t)%p
        l=[[(v[(i+1)%3]-pow(t,j,p)*v[(i+2)%3])%p for j in range(3)]
           for i in range(3)]
        W=tuple(lam*prod(row)%p for row in l)
        V=tuple(lam*prod(col)%p for col in zip(*l))
        assert sum(W)%p==sum(V)%p==0 and prod(W)%p==prod(V)%p
        for s in (1,-1):
            diagonal=[lam*prod(l[i][(i*s+j)%3] for i in range(3))%p
                      for j in range(3)]
            assert sum(diagonal)%p==0 and prod(diagonal)%p==prod(W)%p
        return W,V
    if all_signs:
        for v in product(range(p),repeat=3):
            W,V=data(v)
            for e,y,d,c in group:
                g=tuple(pow(z,c+e*i*d,p)*v[(y+e*i)%3]%p for i in range(3))
                U,R=data(g,e)
                assert U==tuple(W[(y+e*i)%3] for i in range(3))
                assert R==tuple(V[(j+d)%3] for j in range(3))
        print(len(group)*p**3,'signed pairs of triples')
    roots={}
    for s in range(1,p):
        roots.setdefault((-2*s**3)%p,[]).append(s)
    plane=[(1,a,b) for a,b in product(range(p),repeat=2)]
    plane+=[(0,1,a) for a in range(p)]+[(0,0,1)]
    fibres={}
    for v in plane:
        W,V=data(v)
        for s in roots.get(prod(W)%p,[]):
            def point(triple):
                w=[t*pow(s,-1,p)%p for t in triple]
                x=2*pow(w[0],-1,p)%p
                y=(w[1]-w[2])*pow(w[1]+w[2],-1,p)%p
                assert (y*y-x**3-1)%p==0
                return x,y
            pair=point(W),point(V)
            assert pair not in fibres
            fibres[pair]=v,s
    print(p,len(fibres),'distinct regular fibres')
    return len(fibres)


if __name__=='__main__':
    G=group_check()
    counts=[check(p,G,p==7) for p in (7,13,19,31,37,43,67,73)]
    assert counts==[27,27,27,891,1755,891,6075,6075]
