"""Further orientation tests on the rank-four bound."""
from collections import Counter,defaultdict
from itertools import combinations_with_replacement,product,permutations
from functools import lru_cache
from check_rank_four import check,patterns,G,translate


D=((1,0),(0,1),(1,1),(1,2))
A=tuple(translate(0,h) for h in D)
N=tuple(translate(0,(-u,-v)) for u,v in D)
F4=tuple(tuple((x*v-y*u)%3 for x,y in G) for u,v in D)


def requirements(shape):
    return shape[0],tuple(shape[i]-shape[j] for i,j in zip(A,N))


def exceptional(shape):
    ans=0
    for i,f in enumerate(F4):
        t=[sum(s for s,a in zip(shape,f) if a==j) for j in range(3)]
        if len(set(t))>1 and max(t)<sum(t):
            ans|=1<<i
    return ans


@lru_cache(None)
def profile(packet):
    return (exceptional(packet[0]),tuple(sorted(requirements(s) for s in packet if s[0])))


def passes(inc):
    for u in range(4):
        line=[(q,w[u]) for q,w in inc if w[u]]
        for q,s in line:
            if q>1 and q*abs(s)>sum(min(abs(s),abs(x)) for _,x in line if s*x<0):
                return False
    return True


def canonical(inc):
    inc=tuple((s,v) for s,v in inc if any(v))
    if not inc:
        return inc
    lengths=[sum(abs(v[i]) for s,v in inc) for i in range(4)]
    sorted_lengths=sorted(lengths)
    best=None
    for order in permutations(range(4)):
        if [lengths[i] for i in order]!=sorted_lengths:
            continue
        for signs in product(*[(-1,1) if x else (1,) for x in sorted_lengths]):
            w=tuple(sorted((s,tuple(e*v[i] for e,i in zip(signs,order))) for s,v in inc))
            if best is None or w<best:
                best=w
    return best


def subsets(weights):
    masks=defaultdict(list)
    masks[0].append(0)
    for i,w in enumerate(weights):
        old=[(key,tuple(vals)) for key,vals in masks.items()]
        for key,vals in old:
            masks[key+w].extend(x|1<<i for x in vals)
    return masks


@lru_cache(None)
def feasible(inc,edge_ids=()):
    if not edge_ids and all(q==1 for q,v in inc):
        return True
    weights=[sum(y*1000**j for j,y in enumerate(v)) for q,v in inc]
    n=len(weights)
    h=n//2
    a=subsets(weights[:h])
    b=subsets(weights[h:])
    zeros=sorted([x|(y<<h) for k,vals in a.items() for x in vals
                             for y in b.get(-k,[]) if x or y],key=lambda x:bin(x).count('1'))
    minimal=[]
    for m in zeros:
        if not any(m&s==s for s in minimal):
            minimal.append(m)
    vertices={m:tuple(i for i in range(n) if m>>i&1) for m in minimal}
    cost={}
    for m in minimal:
        val=0
        if edge_ids:
            for i in vertices[m]:
                for j in vertices[m]:
                    if i>=j:
                        continue
                    k=edge_ids[i][j]
                    if k<0 or val>>k&1:
                        val=-1
                    else:
                        val|=1<<k
        cost[m]=val
    minimal=[m for m in minimal if cost[m]>=0]
    byline=[[m for m in minimal if m>>i&1] for i in range(n)]
    def solve(val,blocked,used):
        choices=None
        need=None
        for i,q in enumerate(val):
            if not q:
                continue
            opts=[m for m in byline[i] if not cost[m]&used and not m&blocked[i] and
                  all(val[j] and not m&blocked[j] for j in vertices[m])]
            if len(opts)<q:
                return False
            if choices is None or len(opts)-q<len(choices)-need:
                choices,need=opts,q
        if choices is None:
            return True
        for m in choices:
            nv,nb=val[:],blocked[:]
            for j in vertices[m]:
                nv[j]-=1
                nb[j]|=m^(1<<j)
            if solve(nv,nb,used|cost[m]):
                return True
        return False
    return solve([q for q,v in inc],[0]*n,0)


def sharp_selections(m,rows):
    from check_loss import loss
    B=9*m*m-36*m
    target=2*(9*m)**2
    rows=sorted(rows, key=lambda t:(-t[3],t))
    def visit(i,c,g,l,r):
        if 45*g>target:
            yield r
        for j in range(i,len(rows)):
            t=rows[j]
            if 45*g<=target and t[3]<=0:
                break
            cost=c+t[2]
            if cost>B:
                continue
            gain=g+t[3]
            lost=l+loss(t)
            if 90*lost+2*target>135*B or 90*(lost-gain)+4*target>135*B:
                continue
            yield from visit(j,cost,gain,lost,r+[t])
    yield from visit(0,0,0,0,[])


def variants(m,output_packets=False,representatives=None):
    B=9*m*m-36*m
    options=defaultdict(set)
    for row,p in patterns(m,True,True):
        options[row].add(p if output_packets else profile(p))
    choices=sharp_selections(m,options)
    summary=Counter()
    for sel in choices:
        summary['combined']+=1
        slack=B-sum(t[2] for t in sel)
        loss=sum(t[1]*(sum(t[0])**2+2*sum(x*x for x in t[0])-6*sum(t[0]))
                 for t in sel)
        if 90*loss+4*(9*m)**2>135*B:
            continue
        free=m-sum((sum(t[0])-len(t[0]))*t[1]//9 for t in sel)
        unpaid=max(0,9*free*(free-4)) if free>4 else 0
        slack-=unpaid
        if slack<0:
            continue
        n4=sum(t[1] for t in sel if t[0]==(4,1,1))
        gap=2*(9*m)**2-45*(sum(t[3] for t in sel)-24*n4)
        if gap>0 and gap*gap>45**2*72*n4*slack:
            continue
        summary['money']+=1
        byrow=Counter(sel)
        if representatives is None:
            params=[combinations_with_replacement(options[t],q) for t,q in byrow.items()]
            cases=product(*params)
        else:
            cases=representatives(tuple((tuple(sorted(options[t])),q) for t,q in byrow.items()))
        for parts in cases:
            proj=0
            lines=[]
            for part in parts:
                for variant in part:
                    mask,inc=profile(variant) if output_packets else variant
                    proj|=mask
                    lines.extend(inc)
            if proj!=15:
                continue
            summary['quotient']+=1
            if not passes(lines):
                continue
            summary['orientation']+=1
            out=sel,tuple(sorted(lines)),slack
            if output_packets:
                out+= (tuple(sorted(p for part in parts for p in part)),)
            yield out
    print(summary)


if __name__=='__main__':
    for m in (12,13):
        z=list(variants(m))
        print('orientations before partition',len(z))
        sol=[(p,v,b) for p,v,b in z if feasible(canonical(v))]
        print('after partition',len(sol),feasible.cache_info())
        print(Counter(tuple(s[0] for s in p) for p,v,_ in sol).most_common(8))
