"""The four extension-arithmetic helpers from further.py, without the example."""
def monogenic(BASE,prime,coefs):
    # t^3 = c0 + c1 t + c2 t² with c0=prime*unit
    c0,c1,c2=coefs
    assert c0.val()==1 and c1.val()>=1 and c2.val()>=1
    inv=c0.div().inv()
    def base(x):return x if type(x)==BASE else BASE(x)
    class Ext(tuple):
        def __new__(cls,*s):
            return tuple.__new__(cls,tuple(base(s[i] if i<len(s) else 0) for i in range(3)))
        def __add__(x,y):
            if type(y)!=Ext:y=Ext(y)
            return Ext(*(i+j for i,j in zip(x,y)))
        __radd__=__add__
        def __neg__(x):return Ext(*(-i for i in x))
        def __sub__(x,y):return x+(-y)
        def __rsub__(x,y):return (-x)+y
        def __mul__(x,y):
            if type(y)!=Ext:
                return Ext(*(i*y for i in x))
            w=[base(0)]*5
            for i,b in enumerate(x):
                for j,h in enumerate(y):w[i+j]+=b*h
            for i in range(4,2,-1):
                w[i-3]+=c0*w[i]
                w[i-2]+=c1*w[i]
                w[i-1]+=c2*w[i]
            return Ext(*w[:3])
        __rmul__=__mul__
        def __pow__(x,k):
            if k<0:return x.inv()**(-k)
            if k==0:return Ext(1)
            if k==1:return x
            p=x**(k//2);q=p*p
            return q if k%2==0 else q*x
        def val(x):return min(3*b.val()+i for i,b in enumerate(x))
        def res(x):return x[0].res()
        def div(x,j=1):
            for _ in range(j):
                t=x[0].div()*inv
                x=Ext(x[1]-t*c1,x[2]-t*c2,t)
            return x
        def inv(x):
            assert x.res()
            b=Ext(x.res())
            for _ in range(10):b=b*(2-x*b)
            assert b*x==Ext(1)
            return b
    return Ext,Ext(0,1)
def over(BASE,prime,C,exponent):
    # p=3, e is v(3), stop Kummer peeling before 3e/2
    y=BASE(1)
    while True:
        n=(C-y**3).val()
        if n%3:break
        assert n<3*exponent//2,n
        e=(C-y**3).div(n).res()
        y=y+prime**(n//3)*e
    C0=C*y.inv()**3
    assert n==(C0-1).val() and n<3*exponent//2
    unit=(C0-1).div(n)
    assert unit.res()
    m=n//3
    v=BASE(3)
    if n%3==1:
        coefs=[prime*unit,-v.div(2*m),-v.div(m)]
        EXT,t=monogenic(BASE,prime,coefs)
        X=1+t*prime**m
    else:
        m+=1
        coefs=[unit.inv()*prime,unit.inv()*(v*prime**(2*m)).div(n),unit.inv()*(v*prime**m).div(n)]
        EXT,t=monogenic(BASE,prime,coefs)
        X=1+EXT(prime**m).div()
    Z=X*y
    assert (Z**3-C).val()>70
    return EXT,t,Z
def fix(x,n,prime):
    # choose unit y with x ≡ y³ mod prime^n, or break at first failure
    assert x.res()
    y=type(x)(1 if x.res()==1 else -1)
    while True:
        v=(x-y**3).val()
        if v%3 or v>=n:break
        e=(x-y**3).div(v).res()
        y=y+prime**(v//3)*e
    return y,(x-y**3).val()
def isc(A,B,depth,prime):
    x,y=A.val(),B.val()
    if (x-y)%3:return False
    A=A.div(x); B=B.div(y)
    B=B*(1 if A.res()==B.res() else -1)
    while True:
        v=(A-B).val()
        if v>=depth:return v>depth
        if v%3:return False
        e=(A-B).div(v).res()*B.res()%3
        B=B*(1+prime**(v//3)*e)**3
