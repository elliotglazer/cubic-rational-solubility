"""Reduce the degree-four residual divisors, up to symmetries."""
from nine import cases
from nine_w import rep
from functools import cache
from itertools import product
from collections import Counter

def sym(r):
    for shift,sg,h,c in product(range(3),(-1,1),(-1,1),(-1,1)):
        yield tuple(sg*r[((i*h)%3)*3+(j*c+shift)%3] for i,j in product(range(3),repeat=2))+(sg*h*r[9],)
def shiftr(r,i,j):
    return tuple(r[n]+(i+j,-i,-j)[n//3] for n in range(9))+(3*((r[9]//3+i-j+1)%3-1),)
def wt(r):return sum(map(abs,r))
@cache
def best(r):
    opts=[shiftr(r,i,j) for i,j in product(range(-5,6),repeat=2)]
    w=min(map(wt,opts))
    return min(y for x in opts if wt(x)==w for y in sym(x))
def vectors():
    return sorted({t[-1] for t in cases(4)})
if __name__=='__main__':
    v=vectors()
    reps=sorted({best(rep(l,z)) for l,z in product(v,(-1,0,1))},key=lambda r:(wt(r),r))
    assert len(v)==259 and len(reps)==330 and sum(wt(r)>=5 for r in reps)==291
    assert max(max(map(abs,r)) for r in reps)==4
    print('orbits',len(reps),Counter(map(wt,reps)))
    print('max multiplicity',max(max(map(abs,r)) for r in reps))
    with open('twelve.in','w') as f:
        for r in reps:
            if wt(r)>=5:print(*r,file=f)
