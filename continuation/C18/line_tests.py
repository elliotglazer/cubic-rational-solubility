"""Orientation and common-stabilizer restrictions for rank four."""
from packet_tests import *


GL=tuple(tuple(3*((a*x+b*y)%3)+(c*x+d*y)%3 for x,y in G)
         for a,b,c,d in product(range(3),repeat=4) if (a*d-b*c)%3)
assert len(GL)==48
step=tuple((tuple(translate(i,(u,v)) for i in range(9)),
            tuple(translate(i,(-u,-v)) for i in range(9))) for u,v in D)
tests=sorted([x for x in product((0,1,-1),repeat=4) if any(x)
                and next(y for y in x if y)==1],key=lambda x:sum(abs(y) for y in x))


@lru_cache(None)
def orbit(p):
    return tuple(tuple(sorted(tuple(s[j] for j in h) for s in p)) for h in GL)


def reduced(pp):
    ps=[orbit(p) for p in pp]
    return all(pp<=tuple(sorted(t)) for t in zip(*ps))


@lru_cache(None)
def representatives_one(options,r,group):
    assert all(orbit(p)[g] in options for g in group for p in options)
    ans=[]
    for p in combinations_with_replacement(options,r):
        keep=[]
        for g in group:
            q=tuple(sorted(orbit(z)[g] for z in p))
            if q<p:
                break
            if q==p:
                keep.append(g)
        else:
            ans.append((p,tuple(keep)))
    return ans


def representatives(data,group=tuple(range(48))):
    if not data:
        yield ()
        return
    for p,h in representatives_one(*data[0],group):
        for tail in representatives(data[1:],h):
            yield (p,)+tail


def aggregate(inc):
    for j in range(4):
        lines=[(q,v[j]) for q,v in inc if v[j]]
        t=sum(q==3 and v==3 for q,v in lines)
        if t not in (1,2) or t!=sum(q==3 and v==-3 for q,v in lines):
            continue
        other=sum(q*v for q,v in lines if v>0 and (q,v)!=(3,3))
        if other<6:
            return False
    return True


@lru_cache(None)
def stabilizer(x):
    return sum(1<<i for i,(a,b) in enumerate(step) if x==tuple(x[j] for j in a))


@lru_cache(None)
def response(x,f):
    return tuple(sum(y*(x[a[i]]-x[b[i]]) for y,(a,b) in zip(f,step)) if x[i] else 0
                 for i in range(9))


@lru_cache(None)
def demand(x,f):
    a=response(x,f)
    return sum(abs(y)*n for y,n in zip(a,x)),sum(n for y,n in zip(a,x) if y)


@lru_cache(None)
def capacity(x,p,f):
    a=response(x,f)
    vals=[max([min(abs(y),abs(t)) for y,t in zip(a,response(z,f)) if y*t<0] or [0])
          for z in p]
    return sum(vals),sum(bool(x) for x in vals)


def test(pp):
    ps=Counter(pp)
    fixed={p:stabilizer(p[0]) if r<3 else 0 for p,r in ps.items()}
    for p in sorted(ps,key=lambda p:len(p)):
        x=p[0]
        for f in tests:
            u,v=demand(x,f)
            if not u:
                continue
            for q,r in ps.items():
                if fixed[p]&fixed[q]:
                    continue
                a,b=capacity(x,q,f)
                u-=a*r
                v-=b*r
            if u>0 or v>0:
                return False
    return True


@lru_cache(None)
def translates(s):
    return tuple(tuple(s[translate(i,h)] for i in range(9)) for h in G)


def orbit_test(pp):
    ps=Counter(pp)
    vertices=[]
    for i,(p,r) in enumerate(ps.items()):
        for j in range(r):
            for s in p:
                if not s[0] or not any(requirements(s)[1]):
                    continue
                vertices.append((i,j,r,s))
    def edgekey(x,y):
        i,j,r,s=vertices[x]
        a,b,u,t=vertices[y]
        if r>=3 or u>=3:
            return ('loose',x,y)
        return min(tuple(sorted(((i,j,v),(a,b,w)))) for v,w in zip(translates(s),translates(t)))
    ids={}
    es=[[-1]*len(vertices) for _ in vertices]
    for x,(_,_,r,s) in enumerate(vertices):
        for y,(_,_,u,t) in enumerate(vertices):
            if x>=y or (r<3 and u<3 and stabilizer(s)&stabilizer(t)):
                continue
            k=edgekey(x,y)
            es[x][y]=es[y][x]=ids.setdefault(k,len(ids))
    return feasible(tuple(requirements(s) for i,j,r,s in vertices),tuple(map(tuple,es)))


def run(m):
    count=Counter()
    for sel,lines,slack,pp in variants(m,True,representatives):
        if not aggregate(lines):
            continue
        count['reduced']+=1
        if not test(pp):
            continue
        count['stabilizer']+=1
        if not feasible(canonical(lines)):
            continue
        count['partition']+=1
        if not orbit_test(pp):
            continue
        count['orbit']+=1
        yield sel,lines,slack,pp
    print(count)


def final_types(pp):
    shapes=Counter(tuple(sorted((t for t in p[0] if t),reverse=True)) for p in pp)
    n=shapes[(3,3)]
    if n==2:
        assert shapes==Counter({(3,3):2,(2,2,1,1):1,(3,1,1,1):1,(1,)*6:2})
        assert all(len(p)==(3 if sum(bool(t) for t in p[0])==6 else 9) for p in pp)
        return 'five triangles'
    assert n==3
    ap=[p for p in pp if 3 in p[0]]
    assert len(set(ap))==1 and len(ap)==3
    u=next(i for i,v in enumerate(profile(ap[0])[1][0][1]) if v)
    assert sum(s*max(0,w[u]) for p in pp if p!=ap[0] for s,w in profile(p)[1])<=1
    assert all(4*sum(t*t for t in p[0])-sum(p[0])**2<=0
               or sorted(t for t in p[0] if t)==[2,2,2] for p in pp if p!=ap[0])
    return 'grid'


if __name__=='__main__':
    result=Counter(final_types(pp) for sel,lines,b,pp in run(14))
    print('survivors',result)
    assert result==Counter({'grid':10,'five triangles':2})
