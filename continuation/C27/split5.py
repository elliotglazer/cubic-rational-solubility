"""Split completion, ramified degree ten, and the common pure condition."""
from tamelist import library,label
from itertools import product
env=library(5)
for k,v in env.items():
    if k!='__name__' and not k.startswith('_'):globals()[k]=v

def basis(C):
    yield big(C)
    yield small(1+a,C)
    for j in (1,3,4,5):yield small(-1+a**j,C)
def root(r):
    x=F(0)
    for _ in range(8):x=x-(x*(1-x)-r)*(1-2*x).inv()
    assert (x*(1-x)-r).val()>80
    return x
def profile(j=0):
    el=-a**11*4**j
    C=1-el
    M0=C*el.div(10)
    P,N=list(basis(C)),list(basis(C.inv()))
    V=[h for h,z in P+N]
    B0=[M0]+[root(M0*a**(3*i))-1 for i in range(5)]
    print('j',j)
    for l,B in [('W+',V[:6]),('W-',V[6:]),('W0',B0),('L',V),('L+X₀',V+B0)]:
        print(l,sorted(span(B)))
    G=[a]+[1+a**n for n in range(1,16) if n%3 or n==15]
    for nm,h in [('ζ',zeta),('β',beta)]:
        print(nm,[row(span(b),h,[0]*len(b)) for b in (V[:6],V[6:],V)])
    for nm,B in [('W+',V[:6]),('W-',V[6:]),('L',V)]:
        print(nm)
        t=span(B)
        for i in sorted(t):
            n,k,u=row(span(G),t[i][0],[0]*len(G))
            assert not k
            print(i,u)
    if j==0:label(5,11)
    return C,el

def frac(x,y,d):
    v,w=x.val(),y.val()
    return x.div(v)*y.div(w).inv()*d**((v-w)%3)
def cube_root(v):
    y,n=fix(v,15,a)
    assert n>15
    for _ in range(8):y=y-(v-y**3).div(10)*y.inv()**2
    assert (y**3-v).val()>75
    return y

def offsets(C,el):
    D,d,alpha=over(F,a,C,10)
    print('restriction',[(valcode(x),valcode(D(x),d,45)) for x in [a,1+a,1+a**2,1+a**4,1+a**5]])
    for b,r in product([1,-1],range(3)):
        W=zeta**b*beta**r
        S=[]
        for l in range(3):
            B=W*(1+l*a**2)**3
            g=cube_root((1+el)*(1+el*B).inv())
            gp=cube_root((1+el)*(1+el*B.inv()).inv())
            assert (g-1).val()==6
            def trT(q):return frac(q-zeta,q*zeta-1,d)
            S.append(frac(trT(alpha*g),trT(alpha*gp),d))
        changes=[valcode(frac(S[i],S[j],d),d,45) for i,j in ((1,0),(2,0),(2,1))]
        assert all(n==14 for n,k in changes) and changes[0][1]!=changes[1][1]
        print('λ differences',b,r,changes)
if __name__=='__main__':
    for j in range(3):
        C,el=profile(j)
        if j==0:offsets(C,el)
