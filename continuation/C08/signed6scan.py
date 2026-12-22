import signed6low as lo
import signed6one as so
import signed6disc as sd
import signed6families as sf
import signed_pure as sp
from collections import Counter
import sys

def prime(p):
    z=next(a for a in range(2,p) if a**3%p==1)
    sp.p=p;sd.p=p;lo.setprime(p,z)
def ram(a):
    m=len(a)-1
    if m<1:return m
    g=sp.gcd(a,sp.dep(a))
    d=sp.degree(g)
    if m>=sp.p and d==m:return ram(a[::sp.p])
    if not d:return m
    r=sp.radical(a)
    s=sp.quo(a,r)
    g=sp.gcd(s,r)
    return sp.degree(r)-sp.degree(g)+ram(sp.quo(s,g))
def test(p,idx,l,P):
    prime(p)
    base=lo.solve(l,P)
    co=sd.entries(l,P,base)
    e=P[0]
    ctr=Counter()
    keep=[]
    for t in sd.proj(len(base)):
        F=sd.vals(co,t)
        disc=sd.discr(F)
        x=ram(disc)
        if disc:x+=x%2
        if disc and e:x-=next(q for q,v in enumerate(disc) if v)%2
        ctr[x]+=1
        if x<=(10-e if e else 12):keep.append((t,x))
    print(p,idx,len(base),dict(sorted(ctr.items())),len(keep),keep[:30])
if __name__=='__main__':
    f=sf.families()
    for p in map(int,sys.argv[1:]):
        for idx in sorted(f):test(p,idx,*f[idx])
