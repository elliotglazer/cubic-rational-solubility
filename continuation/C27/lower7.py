from profile7 import *
def cube_root(v):
    y,n=fix(v,21,a)
    assert n>21,(v,n)
    for _ in range(8):
        y=y+(v-y**3).div(14)*y.inv()**2*(-1)
    assert (y**3-v).val()>90
    return y
def optional_cbrt(v):
    if fix(v,21,a)[1]>21:return cube_root(v)
def pt(w,C):
    for i,j in product((0,1,2),repeat=2):
        h=w*(1+i*a**3+j*a**4)**3
        c=optional_cbrt(-h*(1+h)*C.inv())
        if c is not None:return h,c
    raise ValueError('No point')
def frac(x,y,d):
    v,w=x.val(),y.val()
    return x.div(v)*y.div(w).inv()*d**((v-w)%3)
def slope(j,sign,b,r,l=0):
    A=sign*a**4*4**j
    V=-1+a**4
    ell=A*(1+V**3)*(1+A*V**3).inv()
    C=1-ell
    D,d,alpha=over(F,a,C,14)
    W=zeta**b*beta**r
    d0=1+l*a**3
    B=W*(conj(d0)*d0.inv())**3
    g=cube_root((1+ell)*(1+ell*B).inv())
    q=alpha*g
    qb=alpha*conj(g)
    assert (g-1).val()==9
    def trR(H,Z):
        x=1+H
        return frac(1+zeta**2*x-pi*Z,D(x),d)
    def trT(q):
        return frac(q-zeta,q*zeta-1,d)
    kprod=frac(trT(q),trT(qb),d)
    H,z=pt(W.inv(),C)
    p=trR(H,alpha*z)
    total=p*kprod
    vec=[a,1+a**2,1+a**4,1+a**8,1+a**10,1+a**14,1+a**16,1+a**20]
    tab=span([D(v) for v in vec],d,63)
    v=row(tab.copy(),total,[0]*len(vec),d,63)
    print(j,sign,b,r,l,'p,k',valcode(p,d,63),valcode(kprod,d,63),'tot',v)
    return v
if __name__=='__main__':
    for j,sign,b,r in product([0],(1,-1),(1,-1),[0]):
        inf=[slope(j,sign,b,r,l) for l in range(3)]
        assert all(x[0]>22 for x in inf)
        assert len({tuple(x[-1][:2]) for x in inf})==1
        assert len({x[-1][2] for x in inf})==3
