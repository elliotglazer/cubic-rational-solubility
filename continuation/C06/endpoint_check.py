"""Endpoint experiments for C06 R. Uses C27 via mixed_check."""
from mixed_check import library
def test(m,gap,perturbation=0):
    env=library(m)
    a,F,pi,ze,small,span,over,valcode,row=[env[key] for key in ('a','F','pi','zeta','small','span','over','valcode','row')]
    delta=2*m-gap
    assert delta%3 and gap<=3
    C=1-a**delta*(1+perturbation*a**gap)
    def basis(cc,sign):
        out=[]
        for l in range(1,(delta-1)//6+1):
            v=(1+sign*a**l)*(1-sign*a**l).inv()
            out.append(small(v,cc))
        # c from a ratio with V of very high positive valuation.
        out.append(small(a**(m+1),cc))
        if gap==3: out.append(small(-1+a,cc))
        if delta%2==0:
            if sign==1:
                disc=1-4*cc
                unit=disc.div(delta)
                assert unit.res()==1
                r=F(1)
                for _ in range(10): r=(r+unit*r.inv())*F(2).inv()
                assert (r*r-unit).val()>10*m
                h=(a**(delta//2)*r-1)*F(2).inv()
                out.append((h,F(1)))
            else:out.append(small(-1+a**(gap//2),cc))
        for n in range(2*m+gap//2+1,3*m+1):
            if n%3==0 and n!=3*m:continue
            if n==3*m:
                x=F(0)
                for _ in range(8):x=x-(x*(1-x)-cc*pi**3)*(1-2*x).inv()
                out.append((x-1,pi))
                continue
            z=a**n
            G=1+z
            q=-z.div(2*m)
            mu=(G-cc)*G.inv()
            c3= -(mu*q*q).div(2*m)
            b=F(-1)
            for _ in range(8):b=b-(b+1-q*b*b+c3*b**3)*(1-2*q*b+3*c3*b*b).inv()
            A=q*b*(q*b-1).inv()
            out.append((cc*G.inv()*A**3-1,-A*(A-1)))
        for H,Z in out: assert (H*(1+H)+cc*Z**3).val()>7*m
        assert len(out)==m+1,(m,gap,sign,len(out))
        assert len(span([h for h,z in out]))==m+1
        return out
    P=basis(C,1);M=basis(C.inv(),-1)
    V=[h for h,z in P+M]
    L=span(V)
    D,rho,alpha=over(F,a,C,2*m)
    T=span([D(x) for x in V],rho,9*m)
    piv=set(T)
    assert len(T)==len(L)-1
    R=[]
    for i,(h,z) in enumerate(P+M):
        x=1+h
        u=1+ze**2*x-pi*alpha**(1 if i<=m else -1)*z
        n,t=u.val(),3*x.val()
        R.append(u.div(n)*D(x).div(t).inv()*rho**((n-t)%3))
    K={}
    for i,v in enumerate(V):
        n,b,f=row(K,v,[int(j==i) for j in range(len(V))])
        if b:continue
        h=D(1)
        for j,k in enumerate(f):
            if k:h=h*R[j]**(k if j<=m else 3-k)
        row(T,h,[0]*len(V),rho,9*m)
    mismatch=sorted(set(T)-piv)
    print(m,delta,perturbation,'L',sorted(L),'P / L',mismatch,flush=True)
    assert len(mismatch)%2==0
    return env,C,P,M,D,rho,alpha
if __name__=='__main__':
    for m,gap in ((4,1),(5,2),(7,1),(7,3),(8,2),(8,3),(10,1),(10,3),(11,2),(11,3)):
        test(m,gap)
