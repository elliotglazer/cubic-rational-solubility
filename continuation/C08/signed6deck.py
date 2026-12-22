"""Deck-invariant signed sextics with six branches. Independent direct test at 11."""
from collections import Counter
from itertools import product
from math import comb
p=11

class K:
    # a+b*lambda, lambda^2=-3
    def __init__(self,a,b=0):self.a=a%p;self.b=b%p
    def __add__(self,v):
        return K(self.a+v.a,self.b+v.b) if isinstance(v,K) else K(self.a+v,self.b)
    __radd__=__add__
    def __neg__(self):return K(-self.a,-self.b)
    def __sub__(self,v):return self+(-v)
    def __mul__(self,v):
        if isinstance(v,K):return K(self.a*v.a-3*self.b*v.b,self.a*v.b+self.b*v.a)
        return K(v*self.a,v*self.b)
    __rmul__=__mul__
    def __pow__(self,k):
        assert k>=0
        t=K(1)
        for _ in range(k):t=t*self
        return t
    def conj(self):return K(self.a,-self.b)
lam=K(0,1)

def times(X,Y):
    T=[K(0)]*(len(X)+len(Y)-1)
    for i,x in enumerate(X):
        for j,y in enumerate(Y):T[i+j]+=x*y
    return T
def power(sign,k):
    return [comb(k,i)*sign**(k-i) for i in range(k+1)]
def twist(A):return [z*lam**i for i,z in enumerate(A)]

def trim(a):
    a=[v%p for v in a]
    while a and not a[-1]:a.pop()
    return a
def base(A):
    assert all(not z.b for z in A)
    return trim([z.a for z in A])
def scale(a,c):return trim([x*c for x in a])
def sub(a,b):return trim([u-v for u,v in zip(a+[0]*len(b),b+[0]*len(a))])
def mul(a,b):
    z=[0]*(len(a)+len(b))
    for i,x in enumerate(a):
        for j,y in enumerate(b):z[i+j]+=x*y
    return trim(z)
def div(a,b):
    a=a[:];assert b
    z=[0]*max(0,len(a)-len(b)+1)
    while len(a)>=len(b):
        j=len(a)-len(b);z[j]=a[-1]*pow(b[-1],-1,p)%p
        for i,x in enumerate(b):a[j+i]-=z[j]*x
        a=trim(a)
    return z,a
def gcd(a,b):
    while b:a,b=b,div(a,b)[1]
    return scale(a,pow(a[-1],-1,p))
def excess(a,n,d):
    # Count finite roots of multiplicity nonzero mod n, plus infinity in degree d.
    assert a and n in (2,3)
    count=int((d+1-len(a))%n!=0)
    while len(a)>1:
        g=gcd(a,trim([i*x for i,x in enumerate(a)][1:]))
        r,rem=div(a,g);assert not rem
        if len(r)==1:
            assert all(not x for i,x in enumerate(a) if i%p)
            a=a[::p];continue
        # r has the roots with multiplicity prime to p, each once.
        j=1
        while len(r)>1:
            a,rem=div(a,r);assert not rem
            z=gcd(a,r)
            if j%n:count+=len(r)-len(z)
            j+=1;r=z
    return count
def evalat(A,t):return sum(a*t**i for i,a in enumerate(A))%p

def profiles():
    for m,r,e,v,j in product((1,2),(1,2),(0,1,2),(0,3),(0,3)):
        if 3*e+2*v>6:continue
        i=j+e+v+r-3
        if i<0 or e*i%3:continue
        gm=9 if (m,r)==(2,2) else 6
        if 9*m>min(6*j+2*gm,6*i+36-4*gm):continue
        yield m,r,e,v,i,j
def cubic_forms(j):
    assert j in (0,3)
    lines=[(K(1),K(a,b)) for a,b in product(range(p),repeat=2)]+[(K(0),K(1))]
    scalars=[K(1,b) for b in range(p)]+[lam]
    for a,b in lines if j else lines[:1]:
        for t in scalars:
            yield [t*comb(j,k)*a**(j-k)*b**k for k in range(j+1)]
def coeffs(m,r,j,X):
    Y=[a.conj()*(-1)**((i+j+r+(m==2))%2) for i,a in enumerate(X)]
    if m==1:
        U=times(X,power(-1,r));V=times(Y,power(1,r))
        return U,V,[b-a for a,b in zip(U,V)]
    A=times(times(X,power(1,r)),[1,-3,3])
    B=times(times(Y,power(-1,r)),[1,3,3])
    return None,None,[a+b for a,b in zip(A,B)]

def norm(U,V):
    # u=s/lam and x=Z/lam. Output coefficients in 1,x^3,x^6.
    U=twist(U);V=twist(V)
    W=[v-u for u,v in zip(U,V)]
    Q=times(W,W);UV=times(U,V)
    VU=[a-b for a,b in zip(times(V,V),times(U,U))]
    B1=times(VU,[1,0,-9]);B2=times(Q,[0,3*lam,0,-3*lam])
    B3=times(UV,[0,0,0,-3*lam])
    b=[(a-z+c)*lam**3 for a,z,c in zip(B1+[K(0)],B2,B3)]
    c=[-a for a in times(UV,[1,0,9,0,27,0,27])]
    return base(c),base(b),base([27*z for z in Q])
def check(m,r,e,v,i,j):
    reject=Counter()
    for X in cubic_forms(j):
        U,V,R=coeffs(m,r,j,X)
        T=twist(R)
        if any(z.b for z in T):T=[z*lam for z in T]
        H=base(T);assert H
        C,rem=div(H,[0]*(3-e-v)+([1,0,-9] if m==2 else [1]))
        if rem:reject['div']+=1;continue
        assert C and len(C)<=i+1
        if excess(C,3,i)>int(e==0):reject['O']+=1;continue
        assert m==1
        F,G,H=norm(U,V)
        if any(all(evalat(z,t)==0 for z in (F,G,H)) for t in range(1,p)):
            reject['vertical']+=1;continue
        d=sub(mul(G,G),scale(mul(F,H),4))
        if d and excess(d,2,0)>2:reject['disc']+=1;continue
        m0=next(i for i,x in enumerate(F) if x)
        ref=[[3,0,3,0,8,0,5,0,1],[0,2,0,4,0,5],[0,0,4]]
        assert all(z==scale([0]*m0+base,F[m0]*pow(3,-1,p)) for z,base in zip((F,G,H),ref))
        reject['genus']+=1
    assert sum(reject.values())==(p+1)*((p*p+1) if j else 1)
    return reject
if __name__=='__main__':
    print('m r e v i j | div O vertical disc genus')
    total=Counter()
    for P in profiles():
        n=check(*P);total.update(n)
        print(*P,'|',*(n[k] for k in 'div O vertical disc genus'.split()))
    print('totals',dict(total))
