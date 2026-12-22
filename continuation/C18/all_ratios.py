"""All affine triple and quotient ratio checks."""
from ratio import *
from check_loss import heads


def lower(m,pp):
    for i in range(2):
        M=m*(1+2*i)
        j=M//2
        tot=sum(max(sum(j*(p+n)+2*c for p,n,c in summarize(s)[i::2])
                    for s in options)*r for options,r in pp)
        if tot<8*j*(M-j):
            return False
    return True


@lru_cache(None)
def magnitudes(p):
    out=[]
    for u in range(4):
        for grouped in (False,True):
            counts=Counter()
            for s in p:
                if grouped:
                    x,y,z=[sum(t for t,v in zip(s,F4[u]) if v==i) for i in range(3)]
                else:
                    x,y,z=s[0],s[A[u]],s[N[u]]
                if x and y!=z:
                    counts[y-z]+=x
            out.append(tuple(sorted(counts.items())))
    return tuple(out)


def needed(m,i):
    return (m*(1+2*(i%2)))//2


def passes_magnitude(m,pp):
    for i,vals in enumerate(zip(*(magnitudes(p) for p in pp))):
        M=m*(1+2*(i%2))
        j=M//2
        c=Counter()
        for v in vals:
            for x,p in v:
                c[x]+=p
        pairs=sum(min(c[x],c[-x]) for x in c if x>0)
        b=(sum(c.values())+pairs)//3
        if i%2:
            b=b//3*3
        if j*(M-b-j)>sum(summarize(p)[i][2] for p in pp):
            return False
    return True


def solve(m):
    d=defaultdict(set)
    for row,p in patterns(m,True,True):
        d[row].add(p)
    q=Counter()
    for sel in sharp_selections(m,d):
        q['numerical']+=1
        choices=tuple((tuple(sorted(d[t])),r) for t,r in Counter(sel).items())
        if not lower(m,choices):
            continue
        q['lower']+=1
        for parts in representatives(choices):
            q['oriented']+=1
            pp=tuple(p for part in parts for p in part)
            if not ratio(m,pp,True):
                continue
            q['ratio']+=1
            if not passes_magnitude(m,pp):
                continue
            q['magnitudes']+=1
            inc=tuple(v for p in pp for v in profile(p)[1])
            if not passes(inc) or not aggregate(inc):
                continue
            q['aggregate']+=1
            yield sel,inc,pp
    print(m,q)


def counts(m):
    d=defaultdict(set)
    for row,p in patterns(m,True,True):
        d[row].add(p)
    from math import comb,prod
    z=list(sharp_selections(m,d))
    sel=[p for p in z if lower(m,[(d[t],r) for t,r in Counter(p).items()])]
    n=sum(prod(comb(len(d[t])+q-1,q) for t,q in Counter(p).items()) for p in sel)
    print(m,len(z),len(sel),n)
    return sel


if __name__=='__main__':
    for m in range(14,17):
        z=list(solve(m))
        print(Counter(heads(p) for p,v,pp in z).most_common(8))
