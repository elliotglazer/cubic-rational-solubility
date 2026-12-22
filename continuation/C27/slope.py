"""Independent example of split.md §4 in the quartic field of branch.py."""
from branch import F,D,a,pi,C,zeta,d,z
from extensions import over,isc,fix
from itertools import product

def root(r):
    x=F(0)
    for _ in range(7):
        x=x-(x*(1-x)-r)*(1-2*x).inv()
    assert (x*(1-x)-r).val()>=60
    return x

def normalized(x,Z):
    return (1-x)*(1+zeta**2*x-pi*Z)

def run(b):
    t=b*a
    x=root(t**3)
    G=1-x
    assert fix(G,6,a)[1]==5
    M,s,q=over(F,a,G,4)
    N,r,A=over(M,s,M(C),12)
    print('t/a',b, 'c depth on M',fix(M(C),18,s)[1], 'y depth on D',fix(D(G),18,d)[1])
    emb=lambda v:N(M(v))
    R=D(1)
    B=M(1);X=M(1)
    Q={}
    for i in (1,-1):
        y=root(t**3*C**i)
        g=(1-y)*G.inv()
        h=g.cube_root()
        assert (h-1).val()>=3
        Q[i]=q*h
        R=R*normalized(y,t*z**(i%3)*C**(-1 if i<0 else 0))
        B=B*(Q[i]-zeta)
        X=X*(Q[i]*zeta-1)
    assert (Q[1]+Q[-1]-2*q).val()>=15
    ts=[]
    for i,j in product((0,1,-1),repeat=2):
        y=i*a+j*pi
        f=root(C*y**3)
        if isc(R,D(1-f),18,d) and isc(B,X*(1-f),18,s):
            ts.append((y,f,i,j))
    assert len(ts)==1
    tA,xA,i,j=ts[0]
    print('t_A/a linear coefficients',i,j)
    corr=normalized(xA,tA*A)
    assert (corr-1).val()>=27
    den=N(Q[1]-1)
    num=N(Q[-1]-1)
    x=num.div(num.val())*den.div(den.val()).inv()
    assert fix(x,54,r)[1]>23
    invA=A.inv()
    h=x*(1-t*A*N(Q[1].inv()))*(1-t*invA*N(Q[-1].inv())).inv()*corr.inv()
    main=1-t*(A-invA)
    v=fix(h,54,r)[1]
    v_res=fix(h*main.inv(),54,r)[1]
    print('main grade',v,'remaining',v_res)
    assert v==23 and v_res>23
    out=[]
    for l in (-1,0,1):
        if fix(h*emb((1+l*a).inv()),54,r)[1]>23:
            out.append(l)
    assert len(out)==1
    return out[0]

if __name__=='__main__':
    out={b:run(b) for b in (1,-1)}
    print('first grades',out)
    assert set(out.values())=={1,-1}
