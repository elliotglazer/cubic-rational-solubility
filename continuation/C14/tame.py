"""Tame finite checks for linking.md. Paired orientation uses a common residue ζ, replacing u by 1/u and ζ by ζ² in the conjugate model, and the negative of the second local cup."""
from fractions import Fraction as F
from functools import lru_cache
from itertools import product
import random

class Pad:
    __slots__=('v','r')
    def __init__(self,n,r):
        self.v=n
        self.r=r%p
        assert self.r
    def __mul__(self,b):return Pad(self.v+b.v,self.r*b.r)
    def __truediv__(self,b):return Pad(self.v-b.v,self.r*inv[b.r])
    def __pow__(self,e):return Pad(self.v*e,pow(self.r,e,p))
    def __neg__(self):return Pad(self.v,-self.r)
    def cube(self):return self.v%3==0 and self.r in roots
    def one(self):return self.v==0 and self.r==1
    def idx(self):return six[self.r] if self.v==0 else None
    def root(self):
        if self.cube():return Pad(self.v//3,roots[self.r])
    def __repr__(self):return '%s+%s'%(self.v,self.r)
    def cl(self):return (self.v%3,log[self.r])
    def cup(self,b):return (self.v*log[b.r]-log[self.r]*b.v)%3

def init(prime):
    global p,z,P,Z,roots,inv,log,six,I,A,c3
    p=prime
    z=next(i for i in range(2,p) if (i*i+i+1)%p==0)
    Z=z
    P=p
    for i in range(35):
        P*=p
        Z=(Z-(Z*Z+Z+1)*pow(2*Z+1,-1,P))%P
    roots={i**3%p:i for i in range(1,p)}
    inv={i:pow(i,-1,p) for i in range(1,p)}
    six={1:0,z:1,z*z%p:2}
    log={i:six[pow(i,(p-1)//3,p)] for i in range(1,p)}
    I=Pad(0,1);A=Pad(0,z);c3=Pad(0,3)

def lead(x):
    a,b=x.numerator,x.denominator
    if not a:raise ZeroDivisionError()
    e=0
    while a%p==0:e+=1;a//=p
    while b%p==0:e-=1;b//=p
    return Pad(e,a*inv[b%p])

def calc(u0,s0,wi,conj,debug=False):
    a,Z0=(A,Z) if not conj else (A**2,Z*Z%P)
    if conj:u0=1/u0
    u,s=lead(u0),lead(s0)
    D,E,C,S,H,T=[[lead(f(Z0**i)) for i in range(3)] for f in
        (lambda t:u0-t*s0,lambda t:u0*s0-t,lambda t:u0+t,
         lambda t:s0+t,lambda t:u0-t,lambda t:s0-t)]
    d,e,c,h=[x*y*z for x,y,z in (D,E,C,S)]
    Wcube=d*e/(u**3*h**2)
    if not Wcube.cube():return
    w=Wcube.root()*A**wi
    L=[w if w.v<0 else a**i if w.v>0 else None for i in range(3)]
    if not w.v:
        L=[Pad(0,w.r+(a**i).r) if (w.r+(a**i).r)%p else None for i in range(3)]
        if None in L:
            ix=L.index(None)
            L[ix]=s**3*c**2/(u**3*h**2*c3*a**(2*ix))
    omega=a*L[2]/(a**2*L[1])
    alpha=d/e
    beta= D[2]*E[1]*S[1]/(a*D[1]*E[2]*S[2])
    b=D[1]*E[1]*C[1]/(D[2]*E[2]*C[2])
    psi=c3*S[0]*D[0]*E[0]/(C[1]*C[2])
    rho=c/h
    if alpha.cup(beta) or alpha.cup(psi) or beta.cup(psi):return
    if alpha.v%3 and (not c3.cube() or rho.cl()!=(0,0)):return
    if rho.v%3 and not (alpha.cube() and beta.cube()):return
    if (u.v and s.v) and (not alpha.cube() or psi.v%3 and not beta.cube()):return
    if not alpha.v%3 and beta.v%3:return
    if not alpha.v%3 and not rho.v%3 and b.v%3:return
    if rho.v%3 and b.cup(rho):return
    def K(W,x,m):
        if W.v>0:return I
        if W.v<0:return I/a
        if W.one():
            if x is None:raise ArithmeticError()
            i=(x.idx()*(1+conj))%3
            return a/(m**i)
        if psi.v%3:
            if x is None:raise ArithmeticError()
            return Pad(0,(1-a.r*x.r)*pow(1-a.r*a.r*x.r,-1,p))
        return I
    x=alpha.root()
    y=(I/beta).root()
    xy=x*y if x and y else (alpha/beta).root()
    vals=[]
    for k in (0,1):
        r=(a**k*E[-k])/D[k]
        m=psi*beta**k*rho*u*H[0]*(a**(2*k)*s)*T[-k]
        vals.append(K(alpha*r**3,x*r if x else None,m))
    for j,k in product(range(2),repeat=2):
        W=alpha**j/beta
        x1=y if j==0 else xy
        r=[I,D[2]*E[1]*S[1]/(u*w*h),E[1]/D[1],a*E[1]*E[0]*S[1]/(u*w*h)][j*2+k]
        m=(a**(2*k)*s)*T[-k]/(psi*b**j/(rho**j)*(beta/alpha**j)**k)
        vals.append(K(W*r**3,x1*r if x1 else None,m))
    g=vals[1]/vals[0]*vals[3]*vals[4]/(vals[5]*vals[2])
    cyc=0
    if alpha.v%3:cyc=beta.v*psi.v*alpha.cup(a)
    total=(g.cup(psi)+cyc)%3
    corrected=(total+(a*omega).cup(psi)+(c3*L[0]).cup(u))%3
    names=['a','three','u','s','w']+[letter+str(i) for letter in 'D ECSHTL'.replace(' ','') for i in range(3)]
    fs=[a,c3,u,s,w]+D+E+C+S+H+T+L
    if debug:print('raw',p,conj,'us',u,s,'w',w,'a,b,ps,r',alpha,beta,psi,rho, 'K',vals,g,'cyc,total,corr',cyc%3,total,corrected)
    Z2=s*S[0]*C[0]**2/(u*L[0]*h)
    chi=u*E[0]/D[0]
    corrected2=(corrected+Z2.cup(chi))%3
    return names,fs,total,(corrected,corrected2)

def pair(u,s,i,debug=False):
    u,s=F(u),F(s)
    v=calc(u,s,i,False,debug)
    if not v:return
    vc=calc(u,s,i,True,debug)
    if not vc:raise ArithmeticError('inconsistent')
    names,f,x,t=v
    _,fc,xc,tc=vc
    return names,f,fc,(x-xc)%3,tuple((v-w)%3 for v,w in zip(t,tc))

def random_site(j):
    j=j%12
    pick=lambda:random.randint(1,p-1)
    tilt=lambda a:a+p**random.randint(1,5)*pick()
    root=lambda:Z**random.randint(0,2)
    if j==0:
        d=random.choice([1,2,4,5]);e=3-d%3
        u=F(1+p**d*pick());s=u+random.choice([1,-1])*p**(d+e%3+1)*pick()
        return u*root(),s*root()
    if j==1:
        return tilt(root()),tilt(root())
    if j==2:
        return tilt(-root()),tilt(-root())
    if j==3:
        return tilt(-root()),pick()
    if j==4:
        return tilt(-root()),tilt(root())
    if j==5:
        return tilt(root()),tilt(-root())
    if j==6:
        return tilt(-root()),F(p)**random.choice([1,2,-1,-2])*pick()
    if j==7:
        return F(p)**random.choice([1,2])*pick(),pick()
    if j==8:
        return F(p)**random.choice([1,2])*pick(),tilt(random.choice([1,-1])*root())
    if j==9:
        return F(p)**random.choice([1,2,3])*pick(),F(p)**random.choice([1,2,3,-1,-2,-3])*pick()
    if j==10:
        s=random.randint(2,p-1)
        return tilt(s*root()),s
    return pick()+p*pick(),pick()+p*pick()

def search(primes=(7,13,19,31,61,67,73),n=500):
    random.seed(37)
    cnt={}
    samples=[]
    for prime in primes:
        init(prime)
        for i in range(n):
            u,s=random_site(i)
            for wi in range(3):
                try:out=pair(u,s,wi)
                except ZeroDivisionError:continue
                if not out:continue
                names,f,fc,x,t=out
                key=(i%12)
                cnt.setdefault(key,[0,0,0,0])
                cnt[key][0]+=1;cnt[key][1]+=int(x!=0);cnt[key][2]+=int(t[0]!=0);cnt[key][3]+=int(t[1]!=0)
                samples.append((prime,u,s,wi,key,out))
    return cnt,samples
if __name__=='__main__':
    cnt,samples=search()
    print(cnt)
