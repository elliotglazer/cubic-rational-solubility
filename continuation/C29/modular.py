"""Tate-normal-form point and trace checks for the two pencil quotients."""
from collections import Counter


def primes(n):
    for p in range(7,n+1,6):
        if not any(p%d==0 for d in range(2,int(p**0.5)+1)):yield p


def test(p):
    inv={i:pow(i,-1,p) for i in range(1,p)}
    count=Counter()
    n=0
    for x in range(p):
        for y in range(p):
            g=(y*y+x*y-x**3)%p
            l=((x+1)*y-x*x)%p
            if not l:
                if not g:
                    for q in range(p):count[q]+=1
                continue
            q=g*inv[l]%p;count[q]+=1
            if not q or not x:continue
            a=-inv[q]%p
            s=(-a-inv[x])%p
            N=(y-q*x)%p;D=(-y-x+q)%p
            assert (N*D+x*(x-q)**2)%p==0
            assert (a*(N+D)-x*(1+s))%p==0
            if not N*D or s in (0,1,p-1):continue
            u=N*inv[D]%p
            assert (s*(u-s)*(u*s-1)-a*u*(1+s)**2)%p==0
            assert (-inv[(s+a)%p]-x)%p==0
            assert ((u*(q-x)+q*x)*inv[(1+u)%p]-y)%p==0
            n+=1
    tr={q:p-count[q] for q in range(p)}
    assert sum(tr.values())==-1 and tr[0]==1
    assert all(tr[q]==tr[-inv[q]%p] for q in range(1,p))
    z=next(i for i in range(2,p) if not (i*i+i+1)%p)
    d=Counter()
    for q in range(1,p):
        d[pow(q,(p-1)//3,p)]+=tr[q]
    assert d[z]==d[z*z%p]
    T=d[z]-d[1]
    assert (T-2*p)%9==0
    return n,T

if __name__=='__main__':
    count=0
    for p in primes(199):
        n,T=test(p);count+=n
        print(p,n,T,(T-2*p)//9)
    print('points checked',count)


def frobenius_basis():
    from cover_lattice import eliminate
    rows=[]
    for p in (7,13,19,43):
        z=next(i for i in range(2,p) if not (i*i+i+1)%p)
        logs={1:0,z:1,z*z%p:2}
        row=[logs[pow(k,(p-1)//3,p)] for k in [z,1+2*z,5,2]]
        rows.append(row)
        print(p,z,test(p)[1],row)
    assert len(eliminate(rows))==4


if __name__=='__main__':frobenius_basis()
