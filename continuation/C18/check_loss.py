"""Exact integer packet inequalities. No orientation or incidence search."""
from collections import Counter
from check_rank_four import check


def loss(t):
    ell=sum(t[0])
    return t[1]*(ell**2+2*sum(x*x for x in t[0])-6*ell)


def heads(sel):
    return tuple(''.join(map(str,t[0])) for t in sel)


def small(m):
    _,choices=check(m)
    b=9*m*m-36*m
    target=2*(9*m)**2
    rows=[sel for sel in choices if
          90*sum(map(loss,sel))+2*target<=135*b]
    print('loss test',m,len(rows))
    final=[]
    for sel in rows:
        cap=sum(t[5] for t in sel)-max(t[5]-t[4] for t in sel)
        if any(t[0]==(3,3) for t in sel) and cap<9:
            continue
        final.append(sel)
    print('weaker sign',len(final))
    return final


def aggregate(sel):
    count=Counter(heads(sel))
    if not count['33']:
        return True
    # Each non-A packet gives at most these per-sign weighted capacities
    # for the lists that remain when m=12 or 13.
    weight={'222':0,'111111111':0,'111111':1,'2211':4,'3111':3}
    for x in sel:
        if x[0] in ((2,2,2),(1,)*6):
            assert x[1]==3
    count.pop('33')
    return sum(q*weight[k] for k,q in count.items())>=6


if __name__=='__main__':
    for m in range(5,14):
        final=small(m)
        left=[heads(sel) for sel in final if aggregate(sel)]
        print('aggregate',left)
        if m==13:
            assert sorted(left)==sorted([('6111',),
                    ('111111','111111','2211','33','33')])
        else:
            assert not left
