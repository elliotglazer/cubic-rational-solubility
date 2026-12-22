from forms import *
def matrix_prod(R,S):
    return [[sum(a*b for a,b in zip(r,c)) for c in zip(*S)] for r in R]
def pw(F,p):
    if any(v%p for v in F.values()):return 0
    return min(sift.remove(v,p)[1] for v in F.values() if v)
def singles(F,p):
    G=[M.deriv(F,i) for i in range(4)]
    singular=[]
    for i in range(4):
        for t in product(range(p),repeat=3-i):
            v=[0]*i+[1]+list(t)
            if val(F,v)%p:continue
            if any(val(d,v)%p for d in G):
                return True,v
            if val(F,v)%(p*p)==0:
                singular.append(v)
    return False,singular
def local(F,p,depth=7,verbose=False,T=Id):
    M.p=p
    if depth<0:return None
    win,v=singles(F,p)
    if verbose:print(' '*depth,depth,display(F,p),win,len(v) if not win else v)
    if win:return [T,v]
    if not v:return False
    rows,piv=M.RREF(v)
    if len(piv)==4:
        # union of branches.
        cand=[([w],[next(k for k,c in enumerate(w) if c)]) for w in v]
    else:cand=[(rows,piv)]
    gap=False
    for rows,piv in cand:
        t=[list(r) for r in Id]
        for i in range(4):
            if i not in piv:t[i][i]=p
        for j,k in enumerate(piv):
            for i in range(4):
                t[i][k]=(rows[j][i]+p//2)%p-p//2
        H=tr(F,t,False)
        s=pw(H,p)
        if not s:
            if len(piv)==1:raise ValueError('bad transformation')
            for w in v:
                t=[[p*u for u in r] for r in Id];j=next(i for i,m in enumerate(w) if m)
                for i in range(4):t[i][j]=w[i]
                z=local(tr(F,t),p,depth-1,verbose,matrix_prod(T,t))
                if z:return z
                if z==None:gap=True
            break
        z=local(primitive(H),p,depth-1,verbose,matrix_prod(T,t))
        if z:return z
        if z==None:gap=True
    if gap:return None
    return False
if __name__=='__main__':
    for a,b in [(-18,7),(-21,4),(-12,25),(-46,9),(-34,81)]:
        for p in [3,2]:
            g=local(model(a,b),p,verbose=True)
            print((a,b),p,g)
    c={}
    for ab,n,m in sift.surviving(250):
        k=tuple(bool(local(model(*ab),p)) for p in (2,3))
        if k not in c:c[k]=[]
        c[k].append(ab)
    for s,entries in c.items():print(s,len(entries),entries[:10])
