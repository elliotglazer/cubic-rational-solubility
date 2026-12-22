"""Check the ordered reference and negative displacement equations in
C09/review-272d1b.tex §§5,12,13. This tests cochain identities only.
Use m=m_{-d}, as in the assembled TeX, and pointwise products over F3.
"""
from collections import namedtuple
from itertools import product
from random import Random

G=namedtuple('G','d th mu r0 s m x j v p l R i k')
# s=psi, p=x', l=j', v=u'-u, R=r'-r, i=Z_1, k=Z_2.
def elt(*args):
    return G(*(a%3 for a in args))
def coords(g):
    d,h,u,r,s,m,x,j,v,p,l,R,i,k=g
    U=-u+d*d
    T=s-d
    P=s*d-v
    q=x+s*h-p
    z=l-j+s*d*h
    W=v*s-2*v*d-2*R
    return U,T,P,q,z,W
def mul(g,h):
    d,t,u,r,s,m,x,j,v,p,l,R,i,k=g
    D,T,U,A,S,M,X,J,V,Y,L,N,I,K=h
    og,tg,*_=coords(g)
    oh,th,*_=coords(h)
    diff=(0,0,0,0,0,
          -t*D,
          d*T-t*D,
          d*A+d*X+t*oh-m*D-d*d*T-d*D*T,
          -s*D,
          -tg*T-t*D,
          t*(oh+V)+d*Y-(m-s*t)*D+tg*d*T+tg*D*T,
          -tg*V-s*oh-(-s*d+2*s*s)*D,
          t*(U-D*D)+d*t*D+d*K,
          -t*D)
    return elt(*(a+b-c for a,b,c in zip(g,h,diff)))
def evaluate(g,h):
    d,t,u,r,s,m,x,j,v,p,l,R,i,k=g
    D,T,U,A,S,M,X,J,V,Y,L,N,I,K=h
    og,tg,P,q,z,W=coords(g)
    oh,th,Q,b,e,B=coords(h)
    # C=(s,P), Q=(q,z). B'=(-mu-P,s), B*=(mu-d^2,-d)
    # All cups transport the second slot.
    left=q*(-U-Q-d*S)+z*S
    J0=t*B+t*(s*(U-D*D+d*D)-P*D)-s*(I-d*K)-P*K
    J1=d*r*S+r*Q
    I0=left-J0-J1
    B1=J+I+D*(X-A)
    B2=K-A
    B3=-D*D+d*D
    B4=-D
    cup=s*(B1-d*B2-t*B3)+P*(B2-t*B4)+q*B3+z*B4
    V0=(u-d*d)*A+d*D*A
    out=(I0,I0-cup+V0)
    return tuple(a%3 for a in out)
def test_global():
    rng=Random(22122026)
    def rnd():
        g=G(*(rng.randrange(3) for _ in G._fields))
        return g._replace(x=(g.r0-g.m-g.d*g.th)%3)
    for _ in range(10000):
        g,h,k=rnd(),rnd(),rnd()
        gh=mul(g,h); hk=mul(h,k)
        assert mul(gh,k)==mul(g,hk)
        w,x,y,z=evaluate(h,k),evaluate(gh,k),evaluate(g,hk),evaluate(g,h)
        assert all((a-b+c-d)%3==0 for a,b,c,d in zip(w,x,y,z))
        _,_,P,q,r,_=coords(g)
        _,_,Q,b,e,_=coords(h)
        _,_,P2,q2,r2,_=coords(gh)
        assert (P+Q+g.d*h.s-P2)%3==0
        assert (q+b+g.th*h.s-q2)%3==0
        assert (r+e+g.d*b+g.th*(Q+g.d*h.s)-r2+g.d*h.r0)%3==0
    print('Negative tensor identities, both closed sums and associativity: 10000 triples')
def test_tame():
    # The mod-three tame group has inertia I, arithmetic Frobenius F,
    # and F I F^{-1} = I^q. The state stores d modulo 9 and F exponent
    # modulo 3. mu(F) is allowed to be either nonzero value or zero.
    def ctr(d): return (d+1)%3-1
    def mult(g,h,mu):
        a,b=g; A,B=h
        return ((a+(1+3*mu*b)*A)%9,(b+B)%3)
    for mu,c,beta,y,z in product(range(3),repeat=5):
        # c_2 = c*d, beta_0=beta*F, V_z a primitive of -d cup c_2.
        def DandI(g,h):
            a,f=g; A,F=h; d=ctr(a); D=ctr(A)
            r=-c*d-beta*f; R=-c*D-beta*F
            V=c*d-beta*f; Vh=c*D-beta*F
            Z=2*c*d*d+y*d+z*f
            Zh=2*c*D*D+y*D+z*F
            Dval=(mu*f-d*d)*R+d*D*R+V*(mu*F-D*D)+d*V*D+Z*D
            Ival=c*(mu*f-d*d)*D+c*d*(mu*F-D*D)+c*d*d*D+d*Zh+d*D*(Vh-R)
            return Dval+Ival-mu*f*R
        def primitive(g):
            a,f=g; d=ctr(a)
            r=-c*d-beta*f
            Z=2*c*d*d+y*d+z*f
            return d*d*r-mu*f*r-d*Z+c*((a-d)//3)+mu*beta*f*f
        elems=list(product(range(9),range(3)))
        for g,h in product(elems,repeat=2):
            gh=mult(g,h,mu)
            assert (DandI(g,h)-primitive(g)-primitive(h)+primitive(gh))%3==0
        # Test vanishing of the total invariant directly by evaluating
        # the cocycle on the tame defining relator. Cohomological
        # evaluation uses the central-extension product.
        def ext(g,h):
            a,b,r=g; A,B,R=h
            p=mult((a,b),(A,B),mu)
            return (*p,(r+R+DandI((a,b),(A,B)))%3)
        left=ext((0,1,0),(1,0,0))
        aux=(0,0,0)
        for _ in range(1+3*mu):
            aux=ext(aux,(1,0,0))
        right=ext(aux,(0,1,0))
        assert left==right,(mu,c,beta,y,z,left,right)
    print('Exact tame primitive: 177147 cochain evaluations')
    print('Tame central extension relator including the mod-nine carry: 243 data')
if __name__=='__main__':
    test_global()
    test_tame()
