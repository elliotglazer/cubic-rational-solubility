from local import *
from refine import *
def jac(F):
    partials=[{M.sub(k,M.unit(i)):k[i]*v for k,v in F.items() if k[i]} for i in range(4)]
    cols=[[G.get(M.sub(n,m),0) for n in mons[5]] for G in partials for m in mons[3]]
    return [list(r) for r in zip(*cols)]
def minor(F,p,rev=False):
    M.p=p
    mat=jac(F)
    if rev: mat=[r[::-1] for r in mat]
    cols=M.RREF(mat)[1]
    assert len(cols)==len(mat)
    T=[[r[i] for i in cols] for r in mat]
    d=1;n=len(T)
    for k in range(n-1):
        i=next(i for i in range(k,n) if T[i][k])
        T[i],T[k]=T[k],T[i]
        t=T[k]
        for j in range(k+1,n):
            s=T[j]
            for p in range(k+1,n):
                s[p]=(s[p]*t[k]-s[k]*t[p])//d
        d=t[k]
    return abs(T[-1][-1])
def factor(F,a,b):
    from math import isqrt
    n=minor(F,10007)
    out={}
    for q in [2,3,abs(a),b,b**3-4*a**3,b**3-3*a**3,abs(b**3-a**3),abs(b**3+a**3),abs(b**3-2*a**3),abs(b**3+4*a**3),abs(b**3-9*a**3),abs(b-a),abs(b+a)]:
        for p,v in divisors(q):
            if n%p:continue
            n,e=remove(n,p)
            out[p]=e
    for p in out:
        if rank(F,p,5)==56:
            out[p]=-out[p]
    q=5
    while n>1:
        M.p=q
        if rank(F,q,5)==56:
            n=gcd(n,minor(F,q))
        if n<=1:break
        if n%q==0:
            n,e=remove(n,q);out[q]=e
        if q>=100:
            print('leftover',n)
            break
        q=next(p for p in sift.prime_list if p>q)
    return out
def witness(F,p):
    if p in [2,3]:return local(F,p)
    M.p=p
    G=[M.deriv(F,i) for i in range(4)]
    for i in range(4):
        for j in range(i,4):
            for x in range(p if i!=j else 1):
                v=[0]*4;v[j]=x;v[i]=1
                if not val(F,v)%p and any(val(g,v)%p for g in G):
                    return v
if __name__=='__main__':
    for (a,b),n,m in sorted((t for t in surviving(250) if extra(t[0])),key=lambda w:max(map(abs,w[0]))):
        F=model(a,b)
        print((a,b),factor(F,a,b),flush=True)
        for p,v in sorted(set(n+m+list(divisors(abs(a*b)))+[(2,1),(3,1)])):
            if p>100000:continue
            print(p,witness(F,p),flush=True)
