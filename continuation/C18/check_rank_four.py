"""Enumerate translation packets for the rank-four projector bounds."""
from collections import Counter
from itertools import product


G = tuple(product(range(3), repeat=2))
def translate(i, direction):
    return 3*((G[i][0]+direction[0])%3)+(G[i][1]+direction[1])%3


def tuplesum(n,r):
    if r==1:
        yield (n,)
        return
    for first in range(n+1):
        for tail in tuplesum(n-first,r-1):
            yield (first,)+tail


def patterns(m,oriented=False,sharp=False):
    B=9*m*m-36*m
    def ok(ell,d):
        return d*ell*(ell-3)<=B and (not sharp or
          45*d*ell*(ell-4)<=45*B-2*(9*m)**2)
    for ell in range(6,1+B,3):
        if not ok(ell,1):
            break
        # d=9 is possible only when 9 ell(ell-3)<=B.
        if ok(ell,9):
            all_shapes=tuplesum(ell,9)
        elif ok(ell,3):
            # At least one translation stabilizes the packet.
            dirs=((1,0),(0,1),(1,1),(1,2)) if oriented else ((1,0),)
            all_shapes=(tuple(t[(x*u+y*v)%3] for x,y in G)
                        for t in tuplesum(ell//3,3) for u,v in dirs)
        else:
            all_shapes=[(ell//9,)*9] if ell%9==0 else []
        for shape in all_shapes:
            if max(shape)==ell or max(shape)>m:
                continue
            if any(sum(t*x[u] for x,t in zip(G,shape))%3 for u in (0,1)):
                continue
            packet={tuple(shape[translate(i,h)] for i in range(9)) for h in G}
            if shape!=min(packet) and ok(ell,9):
                continue
            d=len(packet)
            S=sum(t*t for t in shape)
            cost=d*(ell*ell+S-4*ell)  # four times the Gram budget
            if cost>B:
                continue
            key=tuple(sorted((t for t in shape if t), reverse=True))
            gain=d*(4*S-ell*ell)
            if len(key)==3 and len(set(key))==1:
                gain=0
            if key==(4,1,1):
                gain=24*d
            if sharp:
                loss=d*(ell*ell+2*S-6*ell)
                if 90*loss+4*(9*m)**2>135*B or 90*(loss-gain)+8*(9*m)**2>135*B:
                    continue
            if key==(3,1,1,1):
                cap=3
            else:
                cap=0
            capacity=[]
            for u,v in ((1,0),(0,1),(1,1),(1,2)):
                differences=[a[translate(0,(u,v))]-a[translate(0,(-u,-v))]
                             for a in packet if a[0]]
                capacity.append(tuple(sorted(sum(max(0,e*t) for t in differences)
                                       for e in (-1,1))))
            lo=max(t[0] for t in capacity)
            hi=max(t[1] for t in capacity)
            if key==(3,1,1,1):
                assert (lo,hi)==(1,cap)
            row=(key,d,cost,gain,lo,hi)
            yield (row,tuple(sorted(packet))) if oriented else row


def check(m):
    B=9*m*m-36*m
    target=2*(9*m)**2
    rows=sorted(set(patterns(m)))
    def visit(i,c,g,r):
        if i==len(rows):
            if 45*g>target:
                yield r
            return
        _,_,dc,dg,_,_=rows[i]
        for u in range((B-c)//dc+1):
            yield from visit(i+1,c+u*dc,g+u*dg,r+[rows[i]]*u)
    choices=list(visit(0,0,0,[]))
    print('m',m,'packets',len(rows),'passing both moments',len(choices))
    left=Counter()
    for p in choices:
        capacity=sum(t[5] for t in p)-max(t[5]-t[4] for t in p)
        if any(t[0]==(3,3) for t in p) and capacity<9:
            continue
        left[tuple(t[0] for t in p)]+=1
    print('after partner imbalance',left.most_common(6))
    if m<=11:
        assert left==({((4,1,1),(4,1,1)):1} if m==10 else {})
    return rows,choices

if __name__=='__main__':
    small=[(m,q) for m in range(1,23) for q in range(1,m+1)
           if max(24*q*q,72*q*(m-q),180*q*(m-q)-27*q*(9*q-1))<=9*m*m-36*m]
    assert small==[(22,1)]
    for m in range(5,12):
        rows,choices=check(m)
    for row in rows:
        print(row)
