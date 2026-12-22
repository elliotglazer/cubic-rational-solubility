from certify import *
def trim(a,p):
    a=[v%p for v in a]
    while a and not a[-1]:a.pop()
    return a
def rem(a,b,p):
    a=trim(a,p)
    if not b:raise ValueError()
    while len(a)>=len(b):
        l=a[-1]*pow(b[-1],-1,p)%p
        for j in range(1,len(b)+1):
            a[-j]=(a[-j]-l*b[-j])%p
        a=trim(a,p)
    return a
def pgcd(a,b,p):
    while b:a,b=b,rem(a,b,p)
    return a
def mul(a,b,p):
    if not a or not b:return []
    t=[0]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b):
            t[i+j]=(t[i+j]+x*y)%p
    return trim(t,p)
def power(g,n,f,p):
    x=[1]
    while n:
        if n%2:x=rem(mul(x,g,p),f,p)
        g=rem(mul(g,g,p),f,p);n//=2
    return x
def roots(f,p):
    f=trim(f,p)
    if len(f)<=1:return []
    if len(f)==2:return [-f[0]*pow(f[1],-1,p)%p]
    h=power([0,1],p,f,p)+[0,0];h[1]-=1
    g=pgcd(f,trim(h,p),p)
    if len(g)<len(f):return roots(g,p)
    for k in range(p):
        t=power([k,1],(p-1)//2,g,p)+[0]
        t[0]-=1
        a=pgcd(g,trim(t,p),p)
        if 1<len(a)<len(g):
            t[0]+=2
            b=pgcd(g,trim(t,p),p)
            return roots(a,p)+roots(b,p)+([-k%p] if sum(v*(-k)**i for i,v in enumerate(g))%p==0 else [])
    raise RuntimeError()
def fastpoint(F,p):
    if p in [2,3]:return local(F,p)
    M.p=p
    G=[M.deriv(F,i) for i in range(4)]
    for i in range(4):
        for j in range(i+1,4):
            f=[F.get(tuple(int(k==i)*(3-h)+int(k==j)*h for k in range(4)),0) for h in range(4)]
            for x in roots(f,p):
                v=[0]*4;v[j]=x;v[i]=1
                if not val(F,v)%p and any(val(g,v)%p for g in G):
                    return v
    return witness(F,p)
def cert(a,b):
    F=model(a,b)
    ns=gcd(minor(F,10007),minor(F,10007,True))
    for t in [abs(a),b,b**3-4*a**3,b**3-3*a**3,b**3-4*a**3+3*a*a*b]:
        for p,_ in divisors(t):
            if ns%p==0:
                ns,_=remove(ns,p)
                pt=fastpoint(F,p)
                print(a,b,p,pt)
                assert pt is not None
                M.p=p
                if p in [2,3]:
                    T,v=pt
                    H=tr(F,T)
                else:
                    H,v=F,pt
                assert val(H,v)%p==0 and any(val(M.deriv(H,i),v)%p for i in range(4))
    if ns!=1:
        for p,e in divisors(ns):
            assert p<=sift.prime_list[-1] and rank(F,p,5)==56
    print('other factors',ns)
if __name__=='__main__':
    pairs=sorted((t for t in surviving(250) if extra(t[0])),key=lambda w:max(map(abs,w[0])))
    sift.prime_list=list(sift.primes(100000))
    for (a,b),_,_ in pairs:cert(a,b)
