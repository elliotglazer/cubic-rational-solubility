from five_pen import *
from math import factorial
from fractions import Fraction as Q
from time import monotonic

def detZ(a):
    n=len(a);r=1;d=1
    a=[t[:] for t in a]
    for i in range(n-1):
        if not a[i][i]:
            k=next((k for k in range(i+1,n) if a[k][i]),None)
            if k==None:return 0
            a[i],a[k]=a[k],a[i];r=-r
        h=a[i][i];v=a[i]
        for j in range(i+1,n):
            w=a[j];c=w[i]
            for k in range(i+1,n):w[k]=(w[k]*h-v[k]*c)//d
        d=h
    return r*a[n-1][n-1]
def interpZ(y,x0=0):
    y=list(y);c=[0]*len(y);g=[1]
    for i in range(len(y)):
        v,r=divmod(y[0],factorial(i));assert not r
        for k,z in enumerate(g):c[k]+=v*z
        g=[a-(x0+i)*b for a,b in zip([0]+g,g+[0])]
        y=[b-a for a,b in zip(y,y[1:])]
    return trim(c)
def value(a,x):
    t=0
    for h in reversed(a):t=x*t+h
    return t
def remZ(a,b):
    q=[];a=list(a)
    while len(a)>=len(b):
        w,r=divmod(a[-1],b[-1]);assert not r
        q.append(w)
        for j,c in enumerate(reversed(b)):a[-1-j]-=c*w
        assert a[-1]==0;a.pop()
    return q[::-1],trim(a)
def bdiscZ(a):
    if a[-1]==0:return a[-2]*detZ(matrix(a[:-1],0)) if a[-2] else 0
    w,r=divmod(detZ(matrix(a,0)),a[-1]);assert not r
    return w
def subZ(t):
    B=[]
    for s in range(49):
        a=[value(b,s)+2*t*value(c,s)+t*t*value(d,s) for b,c,d in zip(*PEN)]
        B.append(bdiscZ(a))
    d=interpZ(B)
    h=[(-1)**(i//2)*comb(6,i//2) if i%2==0 else 0 for i in range(13)]
    a,r=remZ(d,h)
    assert len(a)<=17 and not r
    return a+[0]*(17-len(a))
def fjZ():
    return [interpZ(k,-8) for k in zip(*(subZ(t) for t in range(-8,9)))]
def transZ(a,c):
    return [sum(a[j]*c**(j-i)*comb(j,i) for j in range(i,17)) for i in range(17)][::-1]
def main():
    start=monotonic()
    B=fjZ()
    assert [trim([z%P for z in a]) for a in B]==fj(P)
    print('degree R <=16 in both variables',monotonic()-start,flush=True)
    common=[]
    for c in [None,2]:
        def make(t):
            a=[value(f,t) for f in B]
            if c:a=transZ(a,c)
            return detZ(matrix(a,2))
        M=interpZ((make(t) for t in range(-216,217)),-216)
        assert len(M)==419
        assert not any(M[:14]);M=M[14:]
        for j in range(18):
            M,r=remZ(M,[-1,1]);assert not r
        assert M[-1]%P
        common=gcd(common,[z%P for z in M],P)
        print('s-chart',c,'degree of quotient',len(M)-1,'common degree mod p',len(common)-1,'elapsed',monotonic()-start,flush=True)
    assert common==[1]
if __name__=='__main__':main()
def check_table():
    for s in range(2,13):
        D=1-s*s;delta=Q(D,s)
        W0=2*delta**3*(3*s*s+1)
        for a,b in ((1,0),(0,1),(1,1)):
            A0=Q(-D**3*(a+b),2*s);B=Q(b-a,2*s)
            r0=(A0-B*W0)/delta**2
            vals=[]
            for e in [1,-1]:
                z=-s-e;W=(s+e)**3*(3*s*s+3*s*e+1)
                vals.append((B*(-W-W0)/(z*z+delta*z+delta**2)-r0)/z)
            r2=(vals[1]-vals[0])/2;r1=vals[0]+(s+1)*r2
            for z in range(10):
                h=z*z+delta*z+delta**2
                den=h*((z+s)**2-1)
                A=B*W0+h*(r0+r1*z+r2*z*z)
                F=(D**3-3*(s*s+2)*s*z**3)**2+4*s**3*z**9
                M=value([a*a*value(w,s)+2*a*b*value(x,s)+b*b*value(y,s) for w,x,y in zip(*PEN)],z)
                assert M*den==-4*(A*A-F*B*B)
    print('exact pencil norm verified')
