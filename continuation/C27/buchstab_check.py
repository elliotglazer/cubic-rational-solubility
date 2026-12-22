"""Finite combinatorial checks of oneprime.md §§5–6 and smallprime.md."""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations

def verify(values, unit, gap):
    assert sum(values)==3*unit and len(set(values))==len(values)
    counts=Counter()
    seen=set()
    def branch(selected, free, first=False):
        assert selected==tuple(sorted(selected,reverse=True))
        assert selected not in seen
        seen.add(selected)
        u=sum(selected)
        last=selected[-1]
        exact=int((not first or bool(free)) and all(t>last for t in free))
        if first and 2*last>3*unit:
            assert not exact
            return 0
        if u<unit-2*gap:
            assert len(free)>=1
            counts['I']+=1
            val=1-sum(branch(selected+(t,), tuple(v for v in free if v!=t))
                      for t in free if t<last)
            assert exact==val
            return val
        if not first:
            assert u<2*unit-4*gap
        if abs(u-unit)<=2*gap or abs(2*u-3*unit)<=4*gap:
            counts['strip']+=1
        else:
            b=selected if 2*u<3*unit else free
            assert b and unit+gap<=sum(b)<=F(3*unit,2)-gap
            counts['d' if b==selected else 'complement']+=1
        return exact
    signed=1-sum(branch((t,), tuple(v for v in values if v!=t), True)
                 for t in values)
    assert signed==int(len(values)==1)
    return counts

def parts(total, low, prefix=()):
    if total>=low:
        yield prefix+(total,)
    for t in range(low,(total+1)//2):
        yield from parts(total-t,t+1,prefix+(t,))

for unit, low, gap in [(40,7,F(1,2)), (60,12,1)]:
    counts=Counter()
    for values in parts(3*unit,low):
        counts.update(verify(values,unit,gap))
        counts['inputs']+=1
    assert all(counts[v] for v in ['I','d','complement','strip'])
    print('oneprime', unit, low, gap, dict(counts))

for eps in [F(1,100),F(1,200)]:
    gap=eps/4
    count=Counter()
    for i in range(101):
        a=1-2*eps+eps*i/100
        for j in range(1001):
            ell=10*eps+((3-a)/2-10*eps)*j/1000
            u=a+ell
            if abs(u-F(3,2))<=2*gap:
                count['strip']+=1
            else:
                b=min(u,3-u)
                assert 1+gap<=b<=F(3,2)-gap
                count['d' if b==u else 'complement']+=1
    print('smallprime',eps,dict(count))
