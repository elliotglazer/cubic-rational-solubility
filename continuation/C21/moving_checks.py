"""Finite identity and factor pattern checks for the second moving planes."""
from itertools import product
from collections import Counter


def data(p,h,raw=False,alpha0=None):
    inv=lambda x:pow(x,-1,p)
    H=h%p if raw else h**3%p
    D=(9-8*H)%p
    R=H*D%p
    A=(8*H**2-7*H+1)*D%p
    B=(9-7*H)%p
    t=D*(3-8*H)**2*inv(81)%p
    W=-8*(1-H)**2*(3-8*H)**2%p
    P=(1-t)%p
    if P*R*(A-B)*t*W%p==0:return None
    C=(A-t*B)*inv(P)%p
    K=t*(B-A)**2*inv(P)**2%p
    d2=(C*C-4*R)%p
    d=next((x for x in range(1,p) if x*x%p==d2),None)
    if not d:return None
    if alpha0 is not None:
        d=(2*alpha0-C)%p
        assert (d*d-d2)%p==0
    alpha=(C+d)*inv(2)%p
    beta=(C-d)*inv(2)%p
    a=alpha*inv(d)%p
    b=-beta*inv(d)%p
    L=(K-d*d)*inv(R)%p
    assert (W+L*P)%p==0
    gamma=(1+t)*P*inv(t*(B-A))%p
    c0=t*(B-A)*inv(P)**2%p
    def G(A,U,X,q):
        return U**3-3*R*X*X*U+R*A*X**3+3*q*(U*U-A*X*U+R*X*X)
    def section(u,check=False):
        v=inv(u*L)
        r=(L*beta*u-d)*inv(K)%p
        s=(L*alpha*v+d)*inv(K)%p
        j=u*r+v*s
        A1=(a-L*u**3)%p
        B1=(b-L*v**3)%p
        D1=(-a*r**3-b*s**3+(3*a*r+3*b*s-gamma)*inv(K))%p
        J=(-j+(v-u)*inv(d))%p
        if check:
            assert (a*r+u*s-u*inv(d))%p==0 and (v*r+b*s+v*inv(d))%p==0
            assert (u*s*K-(a+u)*d)%p==0 and (v*r*K+(b+v)*d)%p==0
            for x,y,z in [(1,0,0),(0,1,0),(0,0,1),(1,1,0),(1,0,1),(0,1,1),(1,1,1),(1,-1,0),(1,0,-1),(0,1,-1)]:
                M,N,q=(x-r*z)%p,(y-s*z)%p,(u*x+v*y)%p
                X=(M-N)*inv(d)%p
                U0=(a*M+b*N)%p
                U=(U0+t*inv(P)*z*inv(c0))%p
                V=(U+z*inv(c0))%p
                orig=(G(A,U,X,q)-t*G(B,V,X,q)+W*q**3)*inv(P)%p
                val=(A1*x**3+B1*y**3+D1*z**3+3*J*x*y*z)%p
                assert val==orig
        return tuple(val%p for val in (A1,B1*u**3,D1*u**3,J*u**2,(A1*B1*D1+J**3)*u**6))
    return section


def trim(a):
    while a and a[-1]==0:a.pop()
    return a


def sub(a,b,p):
    return trim([((a[i] if i<len(a) else 0)-(b[i] if i<len(b) else 0))%p for i in range(max(len(a),len(b)))])


def mul(a,b,p):
    r=[0]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b):r[i+j]=(r[i+j]+x*y)%p
    return trim(r)


def divmodp(a,b,p):
    a=a[:]
    q=[0]*max(0,len(a)-len(b)+1)
    c=pow(b[-1],-1,p)
    while len(a)>=len(b):
        x=a[-1]*c%p
        k=len(a)-len(b)
        q[k]=x
        for i,y in enumerate(b):a[k+i]=(a[k+i]-x*y)%p
        trim(a)
    return q,a


def gcd(a,b,p):
    if not b:return a
    return gcd(b,divmodp(a,b,p)[1],p)


def power(a,n,b,p):
    t=[1]
    while n:
        if n%2:t=divmodp(mul(t,a,p),b,p)[1]
        a=divmodp(mul(a,a,p),b,p)[1]
        n//=2
    return t


def pattern(a,p):
    z=[]
    rem=a[:]
    if len(gcd(a,trim([i*x%p for i,x in enumerate(a)][1:]),p))>1:return ('multiple',)
    t=[0,1]
    for d in range(1,len(a)):
        if len(rem)==1:break
        t=power(t,p,rem,p)
        b=gcd(rem,sub(t,[0,1],p),p)
        z.extend([d]*((len(b)-1)//d))
        rem=divmodp(rem,b,p)[0]
    return tuple(z)


def interpolate(vals,p):
    a=[];l=[1]
    for i,y in enumerate(vals,1):
        evalat=lambda u:sum(x*i**j for j,x in enumerate(u))%p
        coeff=(y-evalat(a))*pow(evalat(l),-1,p)%p
        a=sub(a,[(-coeff*x)%p for x in l],p)
        l=mul(l,[-i,1],p)
    return a


def polys(section,p,test=False):
    data=[section(i,test) for i in range(1,14)]
    return [interpolate(vals,p) for vals in zip(*data)]


if __name__=='__main__':
    patterns=[Counter() for i in range(5)]
    count=0
    for p in [31,37,43,61,67,73,79,97,103,109,127,139,151,157,163,181,193,199,211,223,229,241,271]:
        seen=set()
        for h in range(1,p):
            if h**3%p in seen:continue
            seen.add(h**3%p)
            f=data(p,h)
            if f is None:continue
            count+=1
            pols=polys(f,p,True)
            for pat,P in zip(patterns,pols):pat[pattern(P,p)]+=1
    print('Checked',count,'parameters;',130*count,'substitutions')
    for label,pat in zip(['A','B','D','Gamma','bad'],patterns):
        print(label,pat.most_common(20))
