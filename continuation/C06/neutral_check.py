"""Exact finite residue verification for C06 AC. No external packages or inputs."""
from itertools import product

def calculation(precision, verbose=False):
    modulus=3**precision
    class F(tuple):
        def __new__(cls,*x):
            return tuple.__new__(cls,[(x[i] if i<len(x) else 0)%modulus for i in range(6)])
        def __add__(x,y):
            if isinstance(y,int):y=F(y)
            if type(y)!=F:return NotImplemented
            return F(*(a+b for a,b in zip(x,y)))
        __radd__=__add__
        def __neg__(x):return F(*(-a for a in x))
        def __sub__(x,y):return x+(-y)
        def __rsub__(x,y):return y+(-x)
        def __mul__(x,y):
            if isinstance(y,int):return F(*(a*y for a in x))
            if type(y)!=F:return NotImplemented
            z=[0]*6
            for i,a in enumerate(x):
                for j,b in enumerate(y):
                    z[(i+j)%6]+=a*b*(-3 if i+j>=6 else 1)
            return F(*z)
        __rmul__=__mul__
        def __pow__(x,n):
            if n<0:return x.inv()**(-n)
            if n==0:return type(x)(1)
            if n==1:return x
            y=x**(n//2)
            return y*y if n%2==0 else y*y*x
        def inv(x):
            assert x.res()
            u=type(x)(x.res())
            for _ in range(10):u=u*(2-x*u)
            assert u*x==type(x)(1)
            return u
        def res(x):return x[0]%3
        def div(x,n=1):
            for _ in range(n):
                assert not x.res()
                x=F(*x[1:],-(x[0]//3))
            return x
        def val(x):
            n=0
            while not x.res() and n<60:
                x=x.div()
                n+=1
            return n

    a=F(0,1)
    pi=a**3
    zeta=(pi-1)*F(2).inv()
    beta=(1+3*pi)*(1-3*pi).inv()
    assert pi*pi==F(-3) and zeta**3==F(1)
    def group(x,prime,ceiling):
        """Return depth and a representative after peeling principal cubes."""
        v=x.val()
        assert v<55
        if v%3:return 0,x
        x=x.div(v)
        y=type(x)(1 if x.res()==1 else -1)
        while True:
            n=(x-y**3).val()
            if n%3 or n>=ceiling:
                return min(n,ceiling+1),x*y.inv()**3
            r=(x-y**3).div(n).res()
            y=y+r*prime**(n//3)
    def g(x):return group(x,a,9)[0]
    answers=[]
    for e,j in product((1,-1),(-1,0,1)):
        W=zeta**e*beta**j
        b=-W**2
        r=-1+a**2
        R=(r**3-1)*(b-1).inv()
        assert (1-R).val()==3
        C=(1-R).div(3).inv()
        M=R*(C*b).inv()
        assert g(W)==7 and g(M)==g(C)==5
        assert g(F(4))==8
        # h_2=-C/a^3, h_1=r^3 h_2.
        assert (a**3-r**3*C-b*(a**3-C)).val()>40
        d,C0=group(C,a,9)
        assert d==5
        # C=C0*y^3, determined through the necessary precision.
        y=F(1 if C.res()==1 else -1)
        while (C-y**3).val()<5:
            n=(C-y**3).val()
            assert n==3
            y=y+(C-y**3).div(n).res()*a
        assert (C-C0*y**3).val()>40
        u=(C0-1).div(5)
        ui=u.inv()
        # rho=a^2/(alpha0-1), alpha0^3=C0, a^6=-3.
        rel=(a*ui,-a**5*ui,-a**3*ui)
        class D(tuple):
            def __new__(cls,*x):
                def embed(v):return v if type(v)==F else F(v)
                return tuple.__new__(cls,[embed(x[i]) if i<len(x) else F(0) for i in range(3)])
            def __add__(x,y):
                if type(y)!=D:y=D(y)
                return D(*(a+b for a,b in zip(x,y)))
            __radd__=__add__
            def __neg__(x):return D(*(-a for a in x))
            def __sub__(x,y):return x+(-y)
            def __rsub__(x,y):return y+(-x)
            def __mul__(x,y):
                if type(y)!=D:return D(*(v*y for v in x))
                z=[F(0)]*5
                for i,v in enumerate(x):
                    for j,w in enumerate(y):z[i+j]+=v*w
                for i in (4,3):
                    for j,t in enumerate(rel):z[i-3+j]+=z[i]*t
                return D(*z[:3])
            __rmul__=__mul__
            __pow__=F.__pow__
            inv=F.inv
            def res(x):return x[0].res()
            def val(x):return min(3*t.val()+j for j,t in enumerate(x))
            def div(x,n=1):
                for _ in range(n):
                    w=x[0].div()*u
                    x=D(x[1]-rel[1]*w,x[2]-rel[2]*w,w)
                return x
        rho=D(0,1)
        alpha0=1+D(a**2).div()
        alpha=alpha0*y
        assert (alpha0**3-C0).val()>80 and (alpha**3-C).val()>80
        def gd(x):return group(x,rho,27)[0]
        def ratio(X,Y):
            n,m=X.val(),Y.val()
            assert n<35 and m<35 and (n-m)%3==0
            return X.div(n)*Y.div(m).inv()
        rest=[gd(D(a))]+[gd(D(1+a**k)) for k in (1,2,4,7,8,9)]
        assert rest==[8,11,14,20,25,26,27],rest
        def points(sign):
            out=[]
            for k in (1,2,3):
                Z=a**k
                t=C0**sign*Z**3
                X=t
                # Newton iterate X(1-X)=t at the small root.
                for _ in range(6):X=X-(X*(1-X)-t)*(1-2*X).inv()
                assert (X*(1-X)-t).val()>40
                L=1+zeta**2*X-pi*alpha0**sign*Z
                out.append((1-X,ratio(L,D(X))))
            assert [g(h) for h,f in out]==[7,8,9]
            return out
        P=points(1)
        N=points(-1)
        def find(target,pts):
            for coeff in product(range(3),repeat=3):
                x=F(1)
                for (h,f),k in zip(pts,coeff):x=x*h**k
                if g(target*x**2)==10:
                    val=D(1)
                    for (h,f),k in zip(pts,coeff):val=val*f**k
                    return coeff,val
            raise ValueError('scalar class missing')
        mixed=[]
        for k in (7,8,9):
            x=1+a**k
            mixed.append(gd(find(x,P)[1]*find(x,N)[1]))
        assert min(mixed)>=25
        cw,p=find(W,N)
        def inv_slope(q):return ratio(q-a*zeta,zeta*q-a)
        kstar=inv_slope(alpha*r)*inv_slope(alpha)**2
        lower=[gd(p),gd(kstar),gd(p*kstar),gd(p*kstar**2)]
        assert lower[:2]==[17,17] and lower[2]>=25 and lower[3]==17
        row=(e,j,tuple(mixed),cw,tuple(lower))
        answers.append(row)
        if verbose:print(row)
    return answers

if __name__=='__main__':
    initial=calculation(14,True)
    assert initial==calculation(21)
    print("All six choices agree at both precisions.")
