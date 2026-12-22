"""Check the split degree-fourteen conic through the branch slope."""
from endpoint_check import test
def evaluate(perturbation=0):
    e,C,P,Q,D,tt,ad=test(7,1,perturbation)
    a,F,pi,ze,small,span,over,valcode,row,isc=[e[k] for k in ('a','F','pi','zeta','small','span','over','valcode','row','isc')]
    t=1-C
    G=1-(ze-1)*t
    assert valcode(G)[0]==20 and valcode(ze)[0]==7
    labels=[h for h,z in P+Q]
    roots=span([D(h) for h in labels],tt,63)
    L=span(labels)
    print("w in L",not row(L.copy(),ze,[0]*16)[1],flush=True)
    M,ts,g=over(F,a,G,14)
    N,tn,an=over(M,ts,M(C),42)
    def emb(x):return N(M(x))
    print("tower",(g-1).val(),valcode(M(C),ts,63),(an-1).val(),flush=True)
    zeta=M(ze)
    def frac(x,y,u):
        i=x.val();j=y.val()
        return x.div(i)*y.div(j).inv()*u**((i-j)%3)
    def fr(FE,alpha,uniformizer,x,y,sgn):
        X=1+x
        return frac(1+ze**2*X-pi*alpha**sgn*y,FE(X),uniformizer)
    def high(cc):
        q=-(G-1).div(14)
        c3=-((G-cc)*G.inv()*q*q).div(14)
        b=F(-1)
        for _ in range(8):b=b-(b+1-q*b*b+c3*b**3)*(1-2*q*b+3*c3*b*b).inv()
        A=q*b*(q*b-1).inv()
        x=cc*G.inv()*A**3-1
        y=-A*(A-1)
        root=g*(1-A)
        assert (x*(1+x)+cc*y**3).val()>80 and (root**3+x).val()>210
        return x,y,root
    pair=high(C),high(C.inv())
    prod=D(1)
    for (h,z,q),s in zip(pair,(1,-1)):
        prod=prod*fr(D,ad,tt,h,z,s)
    b,j,coeff=row(roots.copy(),prod,[0]*16,tt,63)
    assert not j
    print("middle compensation",coeff,flush=True)
    corr=F(1)
    slope=N(1)
    for i,k in enumerate(coeff):
        if k:
            h,z=(P+Q)[i]
            s=1 if i<8 else -1
            corr=corr*h**k
            slope=slope*fr(emb,an,tn,h,z,s)**((s*k)%3)
    from itertools import product
    found=[]
    for i,j in product(range(3),repeat=2):
        qs=[pair[0][2]*ze**i,pair[1][2]*ze**j]
        A,B=M(corr),M(1)
        for q in qs:
            A=A*(q-zeta)
            B=B*(q*zeta-1)
        if isc(A,B,63,ts):found.append((i,j))
    print("matched offsets",found,flush=True)
    assert len(found)==3
    i,j=found[0]
    qs=[pair[0][2]*ze**i,pair[1][2]*ze**j]
    for q,(_,z,_),s in zip(qs,pair,(1,-1)):
        numer=(N(q)-an**s*z)*pi
        denom=N(q*(q-1))
        slope=slope*frac(numer,denom,tn)**(s%3)
    print("slope grade",valcode(slope,tn,189),flush=True)
    # The only possible grade below 123 present in L after restriction is
    # 113, from input grade seven. If zeta belongs to L it may be removed.
    print("w grade",valcode(emb(ze),tn,189),flush=True)
    for i in range(3):
        print("adjusted slope",i,valcode(slope*emb(ze**i),tn,189),flush=True)
if __name__=='__main__':evaluate()
