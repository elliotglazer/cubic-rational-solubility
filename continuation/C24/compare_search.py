"""Find normalized F3 two-cochains for the variation of the negative reference."""
from itertools import product, combinations_with_replacement
from collections import Counter

# A polynomial in the variables g.d, h.d, ... mapped to coefficients mod 3.
def norm(x):
    return {k:v%3 for k,v in x.items() if v%3}
def add(*args):
    c=Counter()
    for a in args: c.update(a)
    return norm(c)
def scale(x,s): return norm({k:v*s for k,v in x.items()})
def mul(*args):
    c={'':1}
    for a in args:
        d=Counter()
        for k,v in c.items():
            for i,j in a.items(): d[''.join(sorted(i+k))]+=j*v
        c=norm(d)
    return c
def var(name):return {name:1}
def sub(x,y):return add(x,scale(y,-1))

symbols='dstqnv'
def vector_at(i):
    return {v:var(chr(ord('A')+6*i+j)) for j,v in enumerate(symbols)}
def compose(G,H):
    GH = {v:add(G[v],H[v]) for v in symbols}
    GH['q']=add(GH['q'],mul(G['t'],H['d']))
    GH['n']=sub(GH['n'],mul(G['s'],H['t']))
    GH['v']=add(GH['v'],mul(G['s'],H['d']))
    return GH
def evaluate(m, g, h):
    a,b=m
    return mul(*([g[v] for v in a]+[h[v] for v in b]))
def df(m):
    g,h,k=map(vector_at, range(3))
    return add(evaluate(m,h,k),scale(evaluate(m,compose(g,h),k),-1),
            evaluate(m,g,compose(h,k)),scale(evaluate(m,g,h),-1))
def target(tridegree):
    g,h,k=map(vector_at,range(3))
    if tridegree=='ddst':
        return mul(k['d'],add(scale(mul(g['d'],h['n']),-1),
            scale(mul(g['s'],h['q']),-1),mul(g['s'],h['d'],h['t']),
            mul(g['s'],g['d'],h['t'])))
    return mul(k['d'],add(scale(mul(g['s'],h['n']),-1),scale(mul(g['s'],g['s'],h['t']),2)))
def basis(tridegree):
    types=dict(zip(symbols,['d','s','t','dt','st','ds']))
    vals=[]
    for i in range(1,4):
        vals.extend(''.join(a) for a in combinations_with_replacement(symbols,i))
    for a,b in product(vals,repeat=2):
        if ''.join(sorted(''.join(types[x] for x in a+b)))==tridegree:
            yield a,b
def solve(t):
    rows={}
    kernels=[]
    def reduce(row,tag):
        while row:
            i=min(row)
            if i not in rows:
                tag=scale(tag,row[i])
                row=scale(row,row[i])
                rows[i]=(row,tag)
                return None
            r,c=rows[i]; m=row[i]
            row=sub(row,scale(r,m)); tag=sub(tag,scale(c,m))
        return tag
    for b in basis(t):
        ans=reduce(df(b),{b:1})
        if ans is not None:kernels.append(ans)
    ans=reduce(target(t),{('Z','Z'):1})
    print(t,'rank',len(rows),'nullity',len(kernels),'correction',ans)
    return ans
if __name__=='__main__':
    for t in ['ddst','dsst']: solve(t)
