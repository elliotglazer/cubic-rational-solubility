"""Additional degree-seven completion of donor7.md. All tests are local."""
from profile7 import *
from lower7 import cube_root,frac

def profile(j):
    ell=a**16*4**j
    C=1-ell
    T=C
    M0=C*ell.div(15)*a
    assert valcode(C*(1-a**16).inv())[1]==0
    assert (a**28-9).val()>90 and M0.val()==2
    P,N=list(basis(C)),list(basis(C.inv()))
    Wp=[x for l,(x,y) in P]
    Wm=[x for l,(x,y) in N]
    Bm=[M0]+[root(M0*a**(3*i))-1 for i in range(7)]
    print('j',j,'classes',valcode(C),valcode(T),valcode(M0))
    for nm,B in [('W+',Wp),('W-',Wm),('W0',Bm),('L',Wp+Wm),('L+W0',Wp+Wm+Bm)]:
        print(nm,sorted(span(B)))
        assert len(span(B))==dict([('W+',8),('W-',8),('W0',8),('L',10),('L+W0',14)])[nm]
    xi=1+a**10
    assert (conj(xi)-xi).val()>90 and (xi-1).val()==10
    for nm,h in [('ζ',zeta),('β',beta),('ξ',xi)]:
        out=[row(span(B),h,[0]*len(B)) for B in (Wp,Wm,Bm,Wp+Wm)]
        print(nm,[v[:2] for v in out],'sum expression',out[-1][-1])
        assert not out[-1][1]
        if nm in ('ζ','ξ'):assert out[0][1] and out[1][1]
        if nm=='ξ':assert out[2][1]
        if nm=='β':assert not out[0][1] and not out[1][1]
    if j==0:
        mism=overD(C,P+N,Bm)
        assert mism==[10,52]
    return C,ell

def offsets(C,ell):
    D,d,alpha=over(F,a,C,14)
    for b,r in product([1,-1],range(3)):
        W=zeta**b*beta**r
        A=[]
        for l in range(3):
            d0=1+l*a**3
            B=W*(conj(d0)*d0.inv())**3
            g=cube_root((1+ell)*(1+ell*B).inv())
            assert (g-1).val()==9
            q=alpha*g
            qb=alpha*conj(g)
            def trT(q):
                return frac(q-zeta,q*zeta-1,d)
            A.append(frac(trT(q),trT(qb),d))
        changes=[valcode(frac(A[i],A[j],d),d,63) for i,j in ((1,0),(2,0),(2,1))]
        assert all(n==22 for n,k in changes) and changes[0][1]!=changes[1][1]
        print('λ differences',b,r,changes)

if __name__=='__main__':
    for j in range(3):
        C,ell=profile(j)
        if j==0:offsets(C,ell)
