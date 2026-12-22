"""Bounds from polynomial identities forced by repeated plane ratios."""
from line_tests import *


@lru_cache(None)
def summarize(p):
    out=[]
    for u in range(4):
        for grouped in (False,True):
            pos=neg=collide=0
            for s in p:
                if grouped:
                    x,y,z=[sum(t for t,v in zip(s,F4[u]) if v==i) for i in range(3)]
                else:
                    x,y,z=s[0],s[A[u]],s[N[u]]
                if y>z:
                    pos+=x
                elif y<z:
                    neg+=x
                elif y:
                    collide+=x*(x-1)//2
            out.append((pos,neg,collide))
    return tuple(out)


def ratio(m,pp,all_directions=False):
    for i,vals in enumerate(zip(*(summarize(p) for p in pp))):
        g=bool(i%2)
        M=3*m if g else m
        j=M//2
        pos,neg,collide=map(sum,zip(*vals))
        if not g and pos==neg==0 and not all_directions:
            continue
        h=M-min(pos,neg)
        if g:
            h=((h+2)//3)*3
        if h>j and collide<j*(h-j):
            return False
    return True


def search(m,level=0):
    q=Counter()
    for sel,lines,b,pp in variants(m,True,representatives):
        if not aggregate(lines):
            continue
        q['aggregate']+=1
        if not ratio(m,pp):
            continue
        q['ratio']+=1
        if level>=1 and not test(pp):
            continue
        q['test']+=1
        if level>=2 and not feasible(canonical(lines)):
            continue
        q['partition']+=1
        if level>=3 and not orbit_test(pp):
            continue
        q['orbit']+=1
        yield sel,lines,b,pp
    print(m,q)


if __name__=='__main__':
    from check_loss import heads
    for m in range(12,16):
        sol=list(search(m))
        count=Counter(heads(p) for p,v,b,pp in sol)
        print(m,count)
        if m==15:
            assert count==Counter({('33','33','3111','2211','2211','2211'):13})
        else:
            assert not count
