"""Exact pure-pencil checks, no fitted coefficients. Integers are ascending lists."""
from math import comb,gcd
from functools import reduce
from signed_pure import disc as modular_disc
def trim(a):
    while a and not a[-1]:a.pop()
    return a
one=[1]
def add(a,b):
    if len(a)<len(b):a,b=b,a
    return trim([x+y for x,y in zip(a,b)]+a[len(b):])
def scale(a,n):return [n*x for x in a] if n else []
def sub(a,b):return add(a,scale(b,-1))
def mul(a,b):
    if not a or not b:return []
    z=[0]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        if x:
            for j,y in enumerate(b):
                if y:z[i+j]+=x*y
    return z
def prod(*a):
    r=one
    for q in a:r=mul(r,q)
    return r
def pw(a,n):return prod(*([a]*n))
def quo(a,b):
    a=a[:];c=[0]*max(0,len(a)-len(b)+1)
    while len(a)>=len(b):
        i=len(a)-len(b);c[i],r=divmod(a[-1],b[-1]);assert not r
        for j,z in enumerate(b):a[i+j]-=c[i]*z
        trim(a)
    assert not a
    return c
def m13(a):return trim([x%13 for x in a])
def det9(P):
    Q=[scale(r,j) for j,r in enumerate(P)][1:]
    rows=[([[]]*i)+P[::-1]+([[]]*(3-i)) for i in range(4)]
    rows+=[([[]]*i)+Q[::-1]+([[]]*(4-i)) for i in range(5)]
    partial={0:one}
    for row in rows:
        new={}
        for mask,c in partial.items():
            for j,v in enumerate(row):
                if not v or (mask>>j)&1:continue
                n=mask^(1<<j)
                a=mul(c,v)
                if bin(mask>>j).count('1')%2:a=scale(a,-1)
                new[n]=add(new.get(n,[]),a)
        partial=new
    v=partial[511]
    return [trim(v[i:i+48]) for i in range(0,len(v),48)]
def disc(kind):
    t=[0,1];b=[1,3];u=[1,-1]
    k=[3,9,24];b2=mul(b,b)
    L=scale(prod(u,u,u,b2),-4)
    h0=sub(scale(b2,2),k)
    C=sub(mul(h0,h0),prod(b2,t,t,t))
    J=[1,1,1];I=[1,-2,1]
    D,E=(mul(J,J),I) if kind==14 else (mul(I,J),J)
    if kind==29:D,E=mul([-1,1],mul(J,J)),[-1,1]
    P=[]
    for i in range(6):
        a=scale(C if i<3 else L,E[i%3]) if i%3<len(E) else []
        h=scale(h0,2) if i==0 else scale(k,2) if i==3 else []
        d=[D[i]] if i<len(D) else []
        P.append(add(a,add([0]*48+h if h else [],[0]*96+d if d else [])))
    A=det9(P)
    assert all(len(a)<=46 for a in A)
    if kind==29:
        assert not any(A[:2])
        return A[2:]
    v=[quo(a,L) for a in A]
    assert [m13(a) for a in v]==modular_disc(kind)
    return v
def ordat(V,i):
    n=0
    while V and sum(x*pow(i,j,13) for j,x in enumerate(V))%13==0:
        from signed_pure import div
        V=div(V,[(-i)%13,1])[0];n+=1
    return n
def odd_count(P):
    from signed_pure import dep,div,gcd
    def part(P):
        if len(P)<=1:return P
        D=dep(P)
        if not D:return part(P[::13])
        g=gcd(P,D)
        h=div(P,g)[0]
        if len(g)==1:return P
        q=part(g)
        z=gcd(h,q)
        from signed_pure import mul
        return mul(div(h,z)[0],div(q,z)[0])
    d=len(part(P))-1
    return d+d%2
def shift(A,c):
    return trim([sum(comb(i,j)*a*c**(i-j) for i,a in enumerate(A) if i>=j) for j in range(len(A))])
def norm_discriminant(A):
    # homogeneous eta substitution z = (b s³-h0)+(b s³+h0) eta, d=1-eta
    b=[1,0,3];h0=[-1,0,3,0,-6];q=[0,0,0]+b
    u=sub(q,h0);v=add(q,h0)
    R=[[] for _ in range(17)]
    for j,a in enumerate(A):
        a=trim([x for c in a for x in (c,0)])
        for i in range(j+1):
            coeff=scale(prod(a,pw(u,j-i),pw(v,i)),comb(j,i))
            for l in range(17-j):
                R[l+i]=add(R[l+i],scale(coeff,(-1)**l*comb(16-j,l)))
    content=reduce(gcd,[x for a in R for x in a])
    return [[x//content for x in a] for a in R]
def shift_eta(A):
    R=[[] for _ in range(17)]
    for j,a in enumerate(A):
        for i in range(j+1):
            R[i]=add(R[i],scale(a,comb(j,i)))
    return R
def quote(A):
    n=prod(pw([1,1],3),[-1,3,-3])
    d=prod(pw([-1,1],3),[1,3,3])
    return [prod(a,pw(d,16-j),pw(n,j)) for j,a in enumerate(A)]
def init(A,s,r):
    # The parameter at a root of b is b itself, s reduces to 2 for positive lift.
    Q=[]
    for g in A:
        if not g:
            Q.append((999,0));continue
        if s in ('root','negative'):
            v=0
            while len(g)>=3:
                aa=g[:]
                h=[0]*(len(g)-2)
                while len(aa)>=3:
                    j=len(aa)-3;h[j],rem=divmod(aa[-1],3)
                    if rem:break
                    aa[j]-=h[j];aa.pop();trim(aa)
                if aa:break
                g=h;v+=1
            val=sum(x*pow(2 if s=='root' else -2,i,13) for i,x in enumerate(g))%13
            Q.append((v,val));continue
        if s=='infty':
            v=max(map(len,A))-len(g)
            assert max(map(len,A))%2
            Q.append((v,g[-1]%13));continue
        g=shift(g,s)
        v=next(i for i,x in enumerate(g) if x)
        Q.append((v,g[v]%13))
    n=min(v+r*i for i,(v,c) in enumerate(Q))
    T=trim([c if v+r*i==n else 0 for i,(v,c) in enumerate(Q)])
    assert T and not n%2
    return n,odd_count(T),ordat(T,0),ordat(T,1),T
if __name__=='__main__':
    for kind in (14,29,39):
        A=disc(kind)
        print('kind',kind,'degree z',len(A)-1)
        R=norm_discriminant(A)
        print('eta degree in s',max(map(len,R))-1)
        for s in (1,-1):
            print(s,'ordinary',init(R,s,0))
            if kind!=29:print(s,'secondary',init(R if s==1 else R[::-1],s,-1))
            print(s,'Lambda',init(quote(R),s,0))
        if kind==29:continue
        B=shift_eta(R)
        for s,r in [(0,3),('root',1),('negative',1),('infty',0)]:
            print(s,'eta-1',init(B,s,r))
