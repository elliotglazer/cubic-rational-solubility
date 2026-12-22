from five_bgcd import *
from five_pen_exact import interpZ,detZ,bdiscZ,remZ,trim
from math import factorial
from fractions import Fraction
from time import monotonic
p=1000000009
zeta=115381398
class K:
    __slots__=('a','b')
    def __init__(self,a=0,b=0):self.a,self.b=a,b
    def __repr__(self):return str((self.a,self.b))
    def __bool__(self):return bool(self.a or self.b)
    def __eq__(self,y):
        if type(y)!=K:return self.a==y and self.b==0
        return self.a==y.a and self.b==y.b
    def __neg__(self):return K(-self.a,-self.b)
    def __add__(self,y):
        if type(y)!=K:return K(self.a+y,self.b)
        return K(self.a+y.a,self.b+y.b)
    __radd__=__add__
    def __sub__(self,y):
        if type(y)!=K:return K(self.a-y,self.b)
        return K(self.a-y.a,self.b-y.b)
    def __rsub__(self,y):return K(y-self.a,-self.b)
    def __mul__(self,y):
        if type(y)!=K:return K(self.a*y,self.b*y)
        a=self.a*y.a;b=self.b*y.b
        return K(a-b,self.a*y.b+self.b*y.a-b)
    __rmul__=__mul__
    def __pow__(self,n):
        if n<0:return (K(1)/self)**(-n)
        v=K(1);t=self
        while n:
            if n%2:v=v*t
            t=t*t;n>>=1
        return v
    def norm(self):return self.a*self.a-self.a*self.b+self.b*self.b
    def conj(self):return K(self.a-self.b,-self.b)
    def __truediv__(self,y):
        if type(y)==K:return (self*y.conj())/y.norm()
        return K(Fraction(self.a,y),Fraction(self.b,y))
    def __rtruediv__(self,y):return K(y)/self
    def __floordiv__(self,y):
        if type(y)==K:return (self*y.conj())//y.norm()
        a,b=divmod(self.a,y),divmod(self.b,y);assert not a[1] and not b[1]
        return K(a[0],b[0])
    def __rfloordiv__(self,y):return K(y)//self
    def __divmod__(self,y):return self//y,0
    def __rdivmod__(self,y):return K(y)//self,0
    def __mod__(self,y):return (self.a+zeta*self.b)%y
    def integer(self):
        assert self.a==int(self.a) and self.b==int(self.b)
        return K(int(self.a),int(self.b))
def ip(y,start=0):
    y=list(y);c=[0]*len(y);g=[1]
    for i in range(len(y)):
        v=(y[0] if type(y[0])==K else K(y[0]))/factorial(i)
        for k,w in enumerate(g):c[k]+=v*w
        g=[a-(start+i)*b for a,b in zip([0]+g,g+[0])]
        y=[b-a for a,b in zip(y,y[1:])]
    return trim(c)
def valK(a,x):
    r=K()
    for w in reversed(a):r=r*x+w
    return r
def quintic(rho,s):
    D=1-s*s;delta=K(D)/s;W0=2*delta**3*(3*s*s+1)
    J=-rho*(s+1);K0=-(rho**2)*(s-1)
    fp=rho*s/(s+1);fm=K(s)/(s-1)
    B=K(D)/(2*s**3)*(fp-fm)
    A0=(fp+fm)*delta**3*D/2
    c0=(A0-B*W0)/(-delta**3)
    c1=(-B*((s+1)**3*(3*s*s+3*s+1)+W0)/(J**3-delta**3)-c0)/J
    def A(z):return B*W0+(z**3-delta**3)*(c0+c1*z)
    def den(z):return (z**3-delta**3)*(z-J)*(z-K0)
    assert A(J)==-B*(s+1)**3*(3*s*s+3*s+1)
    assert A(K0)==-B*(s-1)**3*(3*s*s-3*s+1)
    assert A(0)+B*D**3==fp*den(0) and A(0)-B*D**3==fm*den(0)
    assert J!=K0 and J**3!=delta**3 and K0**3!=delta**3
    # Return coefficients in alpha, each polynomial in Z.
    def terms(z):
        f=(D**3-3*s*(s*s+2)*z**3)**2+4*s**3*z**9
        return s**3*den(z),-2*s**3*A(z),s**3*(A(z)**2-f*B**2)/den(z)
    M=[ip(q) for q in zip(*(terms(z) for z in range(11)))]
    assert all(len(q)<=6 for q in M)
    return [q+[K()]*(6-len(q)) for q in M]
def di(M):
    # M in Z, coefficients split into 3 powers of alpha and then s
    allv=[]
    for s in range(1,66):
        L=[[valK(a,s) for a in row] for row in M]
        c=[]
        for t in range(-8,9):
            z=[x+t*y+t*t*w for x,y,w in zip(*L)]
            assert z[-1]==s**3
            c.append(bdiscZ(z))
        a=interpZ(c,-8)
        allv.append(a+[K()]*(17-len(a)))
    return [interpZ(v,1) for v in zip(*allv)]
def Rmat(rho):
    X=[quintic(rho,s) for s in range(2,13)]
    M=[[[x.integer() for x in ip(w,2)] for w in zip(*r)] for r in zip(*X)]
    W=di(M)
    S=[]
    for j,w in enumerate(W):
        h=[K()]*6+[K((-1)**(i//2)*comb(6,i//2) if i%2==0 else 0) for i in range(13)]
        a,r=remZ(w,h)
        assert not any(r)
        if rho!=1:
            a,r=remZ([u*3**25 for u in a],[K(-1),4*rho+2,K(3)])
            assert not any(r)
        assert len(a)<=25
        S.append(a+[K()]*(25-len(a)))
    return list(zip(*S))
def order(A,alpha,s):
    n=len(A);m=len(A[0])
    B=[transZ1(g,alpha)[::-1] if alpha!=None else g[::-1] for g in A]
    C=[transZ1(g,s)[::-1] if s!=None else g[::-1] for g in zip(*B)]
    return [next((i for i,w in enumerate(row) if w),m) for row in zip(*C)]
def gcdK(a,b):
    while b:
        c=list(a)
        while len(c)>=len(b):
            h=c[-1]/b[-1]
            for j,t in enumerate(b[::-1]):c[-1-j]-=h*t
            trim(c)
        a,b=b,c
    return [v/a[-1] for v in a]
def reduceA(A):
    return [trim([v%p for v in a]) for a in A]
def run7():
    for rho in (K(1),K(0,1)):
        W=Rmat(rho)
        print('rho',rho)
        for a in (0,None,2):
            print(a)
            for s in (0,1,-1,None):
                r=order(W,a,s)
                if r[0]:print(s,r[:r.index(0)+1])
            b=trim([(g[-1] if a==None else valK(g,a)) for g in W])
            for h in (0,1,-1):
                while b and not valK(b,h):b=remZ(b,[K(-h),K(1)])[0]
            g=gcdK(b,[i*f for i,f in enumerate(b)][1:]);print('residual',len(b)-1,'gcd',len(g)-1,'multiple roots',g)
        gcdB(reduceA(W),p)
if __name__=='__main__':run7()
def exact7():
    for rho in (K(1),K(0,1)):
        W=Rmat(rho)
        def cl(a,s,d):
            r=order(W,a,s)
            assert r[d]==0 and all(r[i]>=d-i for i in range(d))
        cl(0,1,6);cl(0,-1,6);cl(0,None,4)
        Z=trim([g[0] for g in W])
        for s in (1,-1):
            for _ in range(6):
                Z,r=remZ(Z,[K(-s),K(1)]);assert not r
        H=[K(1),K(0),K(-3),K(0),K(9)]
        for _ in range(2):
            Z,r=remZ(Z,H);assert not r
        assert len(Z)==1 and Z[0]
        cl(None,0,10)
        if rho==1:
            assert order(W,None,None)[:3]==[1,17,0]
            cl(2,1,6);cl(2,-1,6)
        else:
            Q=trim([g[-1] for g in W]);r=-(1+2*rho)/3
            assert not valK(Q,r) and not valK([i*z for i,z in enumerate(Q)][1:],r)
            assert valK([i*(i-1)*z for i,z in enumerate(Q)][2:],r)
        A=reduceA(W)
        if rho==1:
            d=trim([val(g,2,p) for g in A])
            assert len(odd(d,p))>11
            print('at 2 odd part degree',len(odd(d,p))-1)
        G=[]
        for s in [None,2]:
            T=pj(A,p,s)
            assert len(T)<=548 and (s==None or len(T)==548)
            for z,r in [(0,28),(2,12 if rho==1 else 0)]:
                for _ in range(r):
                    T,h=div(T,[-z,1],p);assert not h
            G=gcd(G,T,p)
        assert G==[1]
        print('rho',rho,'reduced principal gcd one after saturation')
