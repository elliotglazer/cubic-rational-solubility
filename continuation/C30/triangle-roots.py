from fractions import Fraction as Q
from math import gcd,lcm

def evaluate(co,x):
    s=0
    for c in co[::-1]:
        s=s*x+c
    return s

def zoneroots(co):
    if len(co)==2:
        return {-co[0]//co[1]}
    mid=zoneroots([(i+1)*c for i,c in enumerate(co[1:])])
    bound=max(abs(c) for c in co)//abs(co[-1])+2
    nodes=sorted({-bound,bound}|{r+e for r in mid for e in (0,1)})
    out=set()
    for lo,hi in zip(nodes,nodes[1:]):
        L=evaluate(co,lo)
        R=evaluate(co,hi)
        if L==0:out.add(lo)
        if R==0:out.add(hi)
        if L*R>=0:continue
        while lo+1<hi:
            x=(lo+hi)//2
            t=evaluate(co,x)
            if t*L>0:lo=x
            else:hi=x
        if evaluate(co,hi)==0:out.add(hi)
        else:out.add(lo)
    return out
def roots(co):
    d=lcm(*(q.denominator for q in co))
    ci=[int(d*q) for q in co]
    z=gcd(*ci)
    ci=[q//z for q in ci]
    a=ci[-1]
    big=[c*a**(3-i) for i,c in enumerate(ci[:-1])]+[1]
    return sorted(Q(q,a) for q in zoneroots(big) if evaluate(big,q)==0)
def vals(s):
    s=Q(s)
    F=s*s+2*s+4; G=4*s*s+2*s+1
    J=2*s*s+3*s+2;E=s*s-s+1
    H=(2*s-1)*(2-s)/(8*s)
    D=9-8*H
    M=1-8*H
    A=(8*H**2-7*H+1)*D
    B=9-7*H
    alpha=-(2-s)*(s+1)*G/(2*s*F)
    beta=-(2*s-1)*(s+1)*F/(2*s*G)
    d=alpha-beta
    a=alpha/d;b=1-a
    tau=64*(1-H)**2/M
    g=tau-1
    t=D*(3-8*H)**2/81
    gamma=(1+t)*(1-t)/(t*(B-A))
    C=(b-a)*(1-3*tau)+gamma*d*tau**2
    def phi(W):
        L=a*W+b*g**2;N=a*W-b*g
        return W*L**3+g**3*N**3+g*L*N*(a*W**2+C*W+b*g**3)
    # quartic interpolation
    x0,x1,x2,x3,x4=[phi(j) for j in (0,1,-1,2,-2)]
    c4=(x3+x4-4*x1-4*x2+6*x0)/24
    c3=(x3-x4-2*x1+2*x2)/12
    c2=(x1+x2)/2-c4-x0
    c1=(x1-x2)/2-c3
    co=[x0,c1,c2,c3,c4]
    assert co[-1]==a**3*tau
    return co,[s,s-1,s+1,2*s-1,2-s,F,G,J,E],-b*g*g/a, b*g/a

def fac(x):
    n=abs(x.numerator); t=2; r={}
    while n>1:
        if t*t>n:t=n
        if n%t:t+=1;continue
        r[t]=r.get(t,0)+1;n//=t
    return r

def v(x,p):
    n,d=x.numerator,x.denominator
    t=0
    while n%p==0:t+=1;n//=p
    while d%p==0:t-=1;d//=p
    return t

def exps(x,V):
    p=2;q=3; orig=x
    exps=[]
    for z in V:
        r=max(fac(z))
        assert r>3
        e,t=divmod(v(x,r),v(z,r))
        assert not t
        exps.append(e)
        x/=z**e
    return x,exps

def useful():
    for s in range(10,1000):
        co,V,ar,br=vals(s)
        P=[max(fac(t)) for t in V]
        if min(P)<=3 or len(set(P))!=len(P):continue
        yield s,co,V,ar,br
if __name__=='__main__':
    s,co,V,ar,br=next(useful())
    print(s,V)
    print('A',exps(ar,V),'B',exps(br,V))
    for x in roots(co):
        print('root',exps(x,V))
        print('ar−x',exps(ar-x,V))
        print('br−x',exps(br-x,V))

def prescribed(s):
    s=Q(s);F=s*s+2*s+4
    R=(F/(s-1))**3
    return [
        R*(s+1)*(2*s-1)/(2*s*(2-s)),
        R*(2*s-1)/(4*(s+1)*(2-s)),
        R/(s*s*(2-s)),
        R*(2*s-1)/(8*s**3)]
if __name__=='__main__':
    for s in range(3,503):
        co,V,ar,br=vals(s)
        U=prescribed(s)
        assert all(evaluate(co,u)==0 for u in U)
        assert all(br*(ar-u)/(br-u)==v for u,v in zip(U,U[::-1]))
        assert (ar-U[1])/(ar-U[0])==Q(2,(s+1)*(2-s))
        assert (ar-U[2])/(ar-U[3])==Q(2*s*s,(s+1)*(2*s-1))
    print("500 exact rational tests for quartic roots, involution and two ratio identities.")
