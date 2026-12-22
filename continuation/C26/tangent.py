"""Hensel disks verifying sample tangent discriminants in the numerator regime."""
from local import *
from itertools import permutations
from random import Random
def hessian(F):
    def d(H,i):
        return {M.sub(m,M.unit(i)):v*m[i] for m,v in H.items() if m[i]}
    D=[d(F,i) for i in range(4)]
    return D,[[d(A,i) for i in range(4)] for A in D]
def det(Z):
    return sum((-1)**sum(row[i]>row[j] for i in range(4) for j in range(i+1,4))*prod(Z[i][row[i]] for i in range(4)) for row in permutations(range(4)))
def lift(H,D,z,p,pr):
    i=next(i for i,G in enumerate(D) if val(G,z)%p)
    q=p
    while q<pr:
        q*=q
        z[i]=(z[i]-val(H,z)*pow(val(D[i],z),-1,q))%q
    assert val(H,z)%pr==0
    return [x%pr for x in z]
def test(a,b,p):
    F=model(a,b)
    T,x=local(F,p)
    H=tr(F,T)
    D,Qd=hessian(H)
    rand=Random(1000)
    pr=p**50
    out=set()
    for i in range(12):
        z=lift(H,D,[v+p*rand.randrange(pr//p) for v in x],p,pr)
        J=det([[val(C,z) for C in row] for row in Qd])%pr
        assert J
        w,e=sift.remove(-3*J,p)
        assert e<47 and e%2==0 and w%(8 if p==2 else p)==1
        out.add(e-int(p==3))
    print(a,b,p,sorted(out))
if __name__=='__main__':
    for a,b in [(-57,64),(-24,73),(-72,163),(-192,73),(-513,325),(-171,919),(8,279),(-6561,5808592),(-19773,7401700)]:
        for p in [2,3]:
            if a%p==0:test(a,b,p)
