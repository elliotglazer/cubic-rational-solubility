"""Direct finite linear constraints on coefficients for d=6 n=1."""
import signed6one as so
from itertools import product
from math import comb
from collections import defaultdict,Counter
import sys

def setprime(q,z):
    global p,zeta,F,P0,sections
    p=q;zeta=z
    assert z!=1 and z**3%p==1
    P0={0:{0:1,2:-3,4:3,6:-1},3:{1:-6,3:-3}}
    F={0:mul(P0[0],P0[0]),3:mul(P0[0],P0[3],2),6:mul(P0[3],P0[3]),9:{3:4}}
    sections=[]
    for sign in [0,1,-1]:
        z={-1:1,1:-1} if not sign else {1:-1,0:-sign}
        w=mul(pw(z,3),{0:1,1:3*sign,2:3},-1 if sign else 2)
        for j in range(3):
            sections.append((scale(z,zeta**j),w))
def scale(a,n):return {i:(v*n)%p for i,v in a.items() if v*n%p}
def shift(a,n):return {i+n:v for i,v in a.items()}
def mul(a,b,n=1):
    c=defaultdict(int)
    for i,u in a.items():
        for j,v in b.items():c[i+j]+=u*v
    return scale(c,n)
def add(*aa):
    c=defaultdict(int)
    for a in aa:
        for i,u in a.items():c[i]+=u
    return scale(c,1)
def pw(a,n):
    x={0:1}
    for i in range(n):x=mul(x,a)
    return x
def dif(a,b):return add(a,scale(b,-1))
def rref(rows,n):
    piv={}
    for a in rows:
        a=scale(a,1)
        while a:
            j=min(a)
            b=piv.get(j)
            if b is None:
                piv[j]=scale(a,pow(a[j],-1,p))
                break
            a=add(a,scale(b,-a[j]))
    basis=[]
    for j in range(n):
        if j in piv:continue
        v={j:1}
        for k in sorted(piv,reverse=True):
            a=sum(v.get(i,0)*t for i,t in piv[k].items())
            if a%p:v[k]=-a%p
        basis.append(v)
    return basis
def jets(fx,z,k):
    return add(*(mul(c,pw(z,i-k),comb(i,k)) for i,c in fx.items() if i>=k))
def solve(l,profile):
    rr=so.row(l);r=so.restrictions(l,profile)
    n0,n1,u,y=so.coeffs(l,profile);e,h,v,i,j,q,w,A,B,th=profile
    n=n0+2*n1
    na=(n+6)//2+1;nb=(n-3)//2+1
    cols=[]
    for a,(L,U) in enumerate(r[21:]):
        cols.extend((int(a>=na),a if a<na else a-na,-k) for k in range(L,U+1))
    rows=defaultdict(lambda:defaultdict(int))
    # jet numerator at each opposite sheet
    for pos,coeff in enumerate(rr):
        if not coeff:continue
        z,W0=sections[pos];W0=scale(W0,-1 if coeff>0 else 1)
        assert dif(mul(W0,W0),jets(F,z,0))=={}
        WW=[W0];dd=scale(W0,2)
        for a in range(abs(coeff)):
            power=lambda b:max(0,2*b-1)
            M=pw(dd,power(a))
            if a:
                WW.append(dif(mul(pw(dd,2*a-2),jets(F,z,a)),add(*(mul(WW[b],WW[a-b]) for b in range(1,a)))))
            jet={}
            for k,(f,t,ds) in enumerate(cols):
                if (f,t) not in jet:
                    jet[f,t]=add(*(mul(pw(z,t-a+b),mul(WW[b],pw(dd,power(a)-power(b))) if f else M,comb(t,a-b))
                                     for b in (range(a+1) if f else [0]) if t>=a-b))
                for g,val in jet[f,t].items():rows[0,pos,a,g+ds][k]=val
    # At infinity use coordinate Z = - zeta^a s + y and W=s^5 w
    for a in range(3):
        count=sum(abs(rr[b]) for b in (a,a+3,a+6))
        roof=A+B+n1-(count+(w if a else q))//2
        for k,(f,t,ds) in enumerate(cols):
            for b in range(t+1):
                deg=ds+t-b+5*f
                if deg>roof:rows[1,a,f,b,deg][k]=comb(t,b)*pow(-zeta**a,t-b,p)%p
    # At signs use W=+-P0+O(D^6); cap difference at three for this necessary test.
    M=max(0,-min(d for f,t,d in cols))
    for root in (1,-1):
        for sign in (1,-1):
            bound=n0+n1-max(u if root*sign>0 else y,max(u,y)-3)
            for k,(f,t,ds) in enumerate(cols):
                for b,c in (P0 if f else {0:{0:1}}).items():
                    for h2 in range(bound-b-t):
                        val=sum(v1*comb(ds+M+d1,h2)*root**(ds+M+d1-h2) for d1,v1 in c.items() if ds+M+d1>=h2)
                        rows[2,root,sign,b+t,h2][k]+=val*(sign if f else 1)
    space=rref(rows.values(),len(cols))
    basis=[]
    for vec in space:
        ab=[defaultdict(dict),defaultdict(dict)]
        for k,val in vec.items():
            f,t,d=cols[k];ab[f][t][d]=val
        basis.append(ab)
    return basis
def btprod(a,b):
    out={}
    for i,x in a.items():
        for j,y in b.items():
            out[i+j]=add(out.get(i+j,{}),mul(x,y))
    return {i:z for i,z in out.items() if z}
def norm(l,profile,x,y):
    n0,n1,_,_=so.coeffs(l,profile)
    a,b=x;c,d=y
    ac=btprod(a,c);fb=btprod(F,btprod(b,d))
    r=max(max(ac,default=0),max(fb,default=0))
    h=[dif(ac.get(t,{}),fb.get(t,{})) for t in range(r+1)]
    while len(h)<n0+2*n1+7:h.append({})
    for i,k in enumerate(so.row(l)):
        for rep in range(abs(k)):
            z=sections[i][0]
            for j in range(len(h)-2,0,-1):h[j]=add(h[j],mul(z,h[j+1]))
            assert not add(h[0],mul(z,h[1]))
            h=h[1:]
    assert len(h)==7
    shift0=n0+2*profile[4]
    return [shift(u,shift0) for u in h]
def data(K):
    f=open('signed6.in')
    for line in open('signed6extra.log'):
        idx,g,*m=map(int,line.split())
        indic,*h=map(int,next(f).split());assert idx==indic
        l=tuple(h[:4])
        for bound in m:
            v=list(map(int,next(f).split()[:11]))
            k=v[3]+2*v[4]+6-v[0]
            if k<=K:yield k,idx,l,tuple(v[:10]),bound
def probe(K):
    ctr=Counter()
    for k,idx,l,prof,bound in data(K):
        basis=solve(l,prof)
        ctr[(k,len(basis))]+=1
        if len(basis)!=bound:print('change',k,idx,l,prof,bound,len(basis))
        for i,a in enumerate(basis):
            for b in basis[i:]:
                r=norm(l,prof,a,b)
                assert all(min(d,default=0)>=0 and max(d,default=0)<=2*(prof[4]+prof[7]+prof[8]) for d in r)
    print(ctr)
if __name__=='__main__':
    setprime(*(map(int,sys.argv[2:]) if len(sys.argv)>2 else [1000000009,115381398]))
    probe(int(sys.argv[1]))
