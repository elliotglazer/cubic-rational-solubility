"""Small tame totally ramified extensions with sign labels deeper than v(3)."""
from pathlib import Path
from itertools import product
def library(d):
    src=Path('seventh.py').read_text().replace('in range(8):b=', 'in range(10):b=').replace('m=14','m='+str(2*d))
    e={'__name__':'local'}
    exec(src,e)
    return e
def label(d,delta,digit=1,calculate=True):
    e=library(d)
    a,F,pi,ze=map(e.get,('a','F','pi','zeta'))
    C=1+digit*a**delta
    big,small,span,normal,row,over=map(e.get,('big','small','span','normal','row','over'))
    def basis(C):
        yield big(C)
        for j in range(d//3,0,-1):yield small(1+a**j,C)
        for k in range(1,d+1):
            if k==d or (2*d+k)%3:yield small(-1+a**k,C)
    P,N=list(basis(C)),list(basis(C.inv()))
    V=[h for h,z in P+N]
    assert len(V)==2*(d+1)
    L=span(V)
    block=[span(v) for v in (V[:d+1],V[d+1:])]
    assert all(len(B)==d+1 for B in block)
    wk=tuple(int(not row(B.copy(),ze)[1]) for B in block+[L])
    print(d,delta,'w',wk,'L / W',sorted(set(L)-set(block[0])),end=' ',flush=True)
    if not calculate:
        print()
        return
    D,rho,alpha=over(F,a,C,2*d)
    T=span([D(x) for x in V],rho,9*d)
    piv=set(T)
    assert len(T)==len(L)-1
    R=[]
    for i,(h,z) in enumerate(P+N):
        x=1+h
        u=1+ze**2*x-pi*alpha**(1 if i<=d else -1)*z
        n,t=u.val(),3*x.val()
        R.append(u.div(n)*D(x).div(t).inv()*rho**((n-t)%3))
    K={}
    for i,v in enumerate(V):
        n,b,f=row(K,v,[int(j==i) for j in range(len(V))])
        if b:continue
        h=D(1)
        for j,k in enumerate(f):
            if k:h=h*R[j]**(k if j<=d else 3-k)
        row(T,h,[0]*len(V),rho,9*d)
    mismatch=sorted(set(T)-piv)
    print('P / L',mismatch,'sign',sum(x%2==0 for x in mismatch),flush=True)
if __name__=='__main__':
    for d in [5,7,11,13]:
        for delta in range(2*d+2,3*d,2):
            if delta%3:label(d,delta)
