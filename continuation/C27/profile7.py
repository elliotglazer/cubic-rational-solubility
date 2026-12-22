from seventh import *
def realization(j,sign=1):
    A=sign*a**4*4**j
    V=-1+a**4
    ell=A*(1+V**3)*(1+A*V**3).inv()
    assert ell.val()==16
    C=1-ell
    T=C*(1+V**3*C).div(12)
    assert valcode(T)==(4,sign%3)
    M0=C*ell.div(15)*a
    assert M0.val()==2
    print('A sign and j',sign,j,'C digits',(C-1).div(16)[0]%3,(C-1).div(20)[0]%3 if (C-1).val()>=20 else (C-1+sign*a**16).div(20)[0]%3)
    assert (ell-sign*a**16*(1+sign*a**4)).val()>21
    assert (C*(1+V**3)*A-C*ell*(1+A*V**3)).val()>70
    return ell,C,T,M0
def label_bases(T,M0):
    Bt=[T]+[small(-1+a**i,T)[0] for i in range(1,8)]
    if valcode(T)[1]==2:
        H=1+a**2
        for _ in range(8):
            r=H*(1+H)+T
            z=1+2*H;j=z.val()
            assert r.val()>2*j
            H=H-r.div(j)*z.div(j).inv()
        Bt.append(H)
    Bm=[M0]
    for i in range(7):
        Bm.append(root(M0*a**(3*i))-1)
    print('T and M0 bases',sorted(span(Bt)),sorted(span(Bm)))
    assert len(span(Bt))==len(span(Bm))==8
    return Bt,Bm
def root(r):
    x=F(0)
    for _ in range(8):
        x=x-(x*(1-x)-r)*(1-2*x).inv()
    assert (x*(1-x)-r).val()>=60
    return x
def relation(B):
    table={}
    for i,h in enumerate(B):
        expr=[int(j==i) for j in range(len(B))]
        n,b,e=row(table,h,expr)
        if not b:yield e
def overD(C,B,W0):
    D,rho,alpha=over(F,a,C,m)
    assert (alpha**3-C).val()>=90
    R=[]
    for i,(nm,(h,z)) in enumerate(B):
        Z=alpha**(1 if i<8 else -1)*z
        x=1+h
        u=1+zeta**2*x-pi*Z
        y=D(x)
        r,s=u.val(),y.val()
        assert r<108 and s<108
        R.append(u.div(r)*y.div(s).inv()*rho**((r-s)%3))
    V=[h for _,(h,z) in B]
    L=span([D(h) for h in V],rho,63)
    pivots=sorted(L)
    print('res L',pivots)
    target=normal(W0[-2],-1)
    e0=[]
    for b in (V[:8],V[8:]):
        n,k,e=row(span(b),target,[0]*8)
        assert k==0
        e0+=e
    # e0 expresses inverse of the target on both factors.
    h=D(1)
    for j,k in enumerate(e0):
        if k:h=h*R[j]**k
    print('Y0 grade 17 mismatch',e0,row(L.copy(),h,e0,rho,63))
    for e in relation(V):
        h=D(1)
        for j,k in enumerate(e):
            if k:h=h*R[j]**(k if j<8 else 3-k)
        n,b,q=row(L,h,e,rho,63)
        print('relation',e,'pivot',n,b)
    print('mismatch grades',sorted(set(L)-set(pivots)))
    return sorted(set(L)-set(pivots))
def run(j,sign=1,full=True):
    ell,C,T,M0=realization(j,sign)
    Bt,Bm=label_bases(T,M0)
    P=list(basis(C))
    N=list(basis(C.inv()))
    Wp=[x for l,(x,y) in P]
    Wm=[x for l,(x,y) in N]
    print('two W',sorted(span(Wp)),sorted(span(Wm)))
    print('W sum',sorted(span(Wp+Wm)))
    for B in (Wp,Wm):
        print('ζ',row(span(B),zeta,[0]*len(B)))
    assert row(span(Wp),zeta)[1]==0 and row(span(Wm),zeta)[1]
    if full:overD(C,P+N,Bm)
if __name__=='__main__':
    for sign in (1,-1):
        for j in range(3):run(j,sign,j==0)
