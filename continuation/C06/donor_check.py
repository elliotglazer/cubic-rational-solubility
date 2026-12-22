"""C06 W. Explicit local tests in F=Q3(theta), theta^16=-3.
Uses C27 local arithmetic via mixed_check. Finite tests of the chosen
coordinates and filtrations, not a test of the global argument.
"""
from mixed_check import library
from itertools import product
e=library(8)
a,F,pi,ze,beta,small,big,span,over,valcode,row=[e[k] for k in ('a','F','pi','zeta','beta','small','big','span','over','valcode','row')]
def B(x,C):return 1-3*x+3*x*x+(C-1)*x**3
def root(cc):
    h=ze**2
    for _ in range(7):
        h=h-(h*(1+h)+cc).div(8)*(1+2*h).div(8).inv()
    assert (h*(1+h)+cc).val()>115
    return h
def basis(cc):
    yield root(cc),F(1)
    for l in (2,1):yield small(1+a**l,cc)
    for k in [1,3,4,6,7,8]:
        yield small(-1+a**k,cc)
def adjusted_data(i,epsilon,r):
    t=a**19*F(4)**(-i)
    W=ze**epsilon*beta**r
    b=(1+a**11-a**6)*(W-t.div(15)).inv()
    C=1+t*b
    assert (b-1).val()==4
    # F-reciprocal of rho' = theta^5 / (1+z theta^2)
    # (B(rho+z theta^-3)-B(rho))/theta^8
    k=C-1
    u3=k.div(17)
    u2=-a**2-k.div(11)*a**8
    u1=a**5-2-k.div(13)*a**8
    v=b*(W.inv()-W).div(8)
    z=F(1)
    for _ in range(9):z=z-(u3*z**3+u2*z*z+u1*z-v)*(3*u3*z*z+2*u2*z+u1).inv()
    assert z.val()==0 and (u3*z**3+u2*z*z+u1*z-v).val()>100
    s=[a**5,a**5*(1+a**2*z).inv()]
    for S,sign in zip(s,(1,-1)):
        H=C*(S-1)**(-3)
        assert (H+1-b*W**sign*(S*(S-1).inv())**3).val()>100
    return W,b,C,s
def verify(i,epsilon,r,full=False):
    W,b,C,s=adjusted_data(i,epsilon,r)
    P=list(basis(C))
    Q=list(basis(C.inv()))
    V=[h for h,z in P+Q]
    for L in (V[:9],V[9:]):
        assert sorted(span(L))==[8,10,13,17,19,20,22,23,24]
    L=span(V)
    assert sorted(L)==[8,10,11,13,16,17,19,20,22,23,24]
    assert row(L.copy(),W,[0]*18)[0]==14
    assert valcode(W*(P[0][0]*Q[0][0])**(-epsilon))[0]==14
    if not full:return
    D,p,alpha=over(F,a,C,16)
    def aq(q):return (q-ze).div(15)*(q*ze-1).div(15).inv()
    q1,q2=[alpha*(1-S).inv() for S in s]
    for k,l in product(range(3),repeat=2):
        h=aq(q1*ze**k)*aq(q2*ze**l).inv()
        assert (h-1).val()>=15 and valcode(h,p,72)[0]>13
    h1,h2=P[0][0],Q[0][0]
    num=(1+ze**2*(1+h1)-pi*alpha).div(24)
    den=(1+ze**2*(1+h2)-pi*alpha.inv()).div(24)
    dep=valcode(num*den.inv()*(1+h2)*(1+h1).inv(),p,72)[0]
    assert dep>13
    print("Paired offsets verified, root compensation D depth",dep,flush=True)
    def fr(h,z,sigma):
        x=1+h
        return (1+ze**2*x-pi*alpha**sigma*z)*x.div(x.val()).inv()
    Gp=[]
    for v in (1,-1):
        G=1+v*a**22
        rr=D(1)
        for sigma in (1,-1):
            cc=C**sigma
            q=-(G-1).div(16)
            mu=(G-cc)*G.inv()
            c3= -(mu*q*q).div(16)
            d=F(-1)
            for _ in range(8):d=d-(d+1-q*d*d+c3*d**3)*(1-2*q*d+3*c3*d*d).inv()
            A=q*d*(q*d-1).inv()
            h=cc*G.inv()*A**3-1
            z=-A*(A-1)
            assert (h*(1+h)+cc*z**3).val()>100
            # x=1+h has F-valuation 18, restore the normalized factor exactly.
            rr=rr*fr(h,z,sigma)
        Gp.append(valcode(rr,p,72))
    assert set(Gp)=={(52,1),(52,2)}
    print("Grade-22 mixed products",Gp,flush=True)
if __name__=="__main__":
    for i,eps,r in product(range(3),(1,-1),range(3)):
        verify(i,eps,r,(i,eps,r)==(0,1,0))
    print("All 18 local input triples verified, including paired Hensel roots and the scalar sum.")
