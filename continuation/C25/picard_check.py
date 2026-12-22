"""Finite-field checks of the second-digit formulas and the two negative families."""
from itertools import combinations,product


def field(p):
    global prime,zeta,classes,roots
    prime=p
    zeta=next(x for x in range(2,p) if pow(x,3,p)==1)
    classes={i:[1,zeta,pow(zeta,2,p)].index(pow(i,(p-1)//3,p)) for i in range(1,p)}
    roots={pow(i,3,p):i for i in range(1,p)}


def div(a,b):
    return a*pow(b,-1,prime)%prime


def cc(a):
    return classes[a%prime]


def phi(z):
    return cc(div(zeta*zeta*z-1,zeta*z-1))


def coeffs(x,y,u,v):
    b0=div(u-x,u-y)
    c0=div(v-x,v-y)
    b,c=roots[b0],roots[c0]
    def evalroot(t):
        def g(r):
            return r*(r-b)*(r-c)*(r-1)**2%prime
        return cc(div(g(zeta*zeta*t),g(zeta*t)))
    gb,gc,g1=map(evalroot,(b,c,1))
    assert (gb-phi(div(b,c))+phi(b))%3==0
    assert (gc-phi(div(c,b))+phi(c))%3==0
    assert (g1-cc(zeta)+phi(b)+phi(c))%3==0
    A=(phi(b)+phi(c)-cc(zeta))%3
    D=(-phi(div(b,c))+phi(c)-phi(b)-cc(zeta))%3
    assert (gb+gc-2*g1-A)%3==0
    assert (gb-gc-D)%3==0
    for i,j in product(range(3),repeat=2):
        b1=b*pow(zeta,i,prime)%prime
        c1=c*pow(zeta,j,prime)%prime
        assert (phi(b1)+phi(c1)-cc(zeta)-A)%3==0
        assert (-phi(div(b1,c1))+phi(c1)-phi(b1)-cc(zeta)-D)%3==0
    return A,D


def all_cubes(tup):
    return len(set(tup))==4 and len({cc(i-j) for i,j in combinations(tup,2)})==1


def second(tup):
    assert all_cubes(tup)
    x,y,u,v=tup
    A,D=coeffs(x,y,u,v)
    Z,E=coeffs(u,v,x,y)
    assert (D+E)%3==0
    return A,D,(-Z)%3


def root2(a):
    return [x for x in range(prime) if x*x%prime==a%prime]


def family1(s,h):
    p=prime
    if s%p==0:
        return
    ns=div(s**3-1-h**3,3*s)
    for d in root2(s*s-4*ns):
        if d==0 or ns==0:
            continue
        a=pow(div(s-d,s+d),3,p)
        if a==1 or (1+h**3)%p==0:
            continue
        t=div(-1,(a-1)**2*(1+h**3))
        x=t*(a-h**3)%p
        y=t*a*(1-a*h**3)%p
        yield x,y,x*a%p,div(y,a)


def family2(a,b):
    p=prime
    A,B=pow(a,3,p),pow(b,3,p)
    den=(A+B-1)**2
    if (A-B)*(1-A)*(1-B)*den*a*b%p==0:
        return
    if cc((A-B)*(1-A)*(1-B)):
        return
    yield tuple(div(c,den) for c in (A*B,(1-A)*(1-B),B*(1-B),A*(1-A)))


def model(tup):
    x,y,u,v=tup
    assert (x*y-u*v)%prime==0 and (x+y-u-v-1)%prime==0
    b=cc(div(x,y))
    gamma=-cc(div((x-u)*(y-v),(x-v)*(y-u)))%3
    u0=cc(div(x-y,x*y))
    z0=cc(div(x-y,u-v))
    v0=cc(div(u,v))
    return b,gamma,u0,v0,z0


def check():
    totals=[0]*7
    samples={}
    for p in (19,31,37,43,61,67,73,79,97,103,109,127):
        field(p)
        for i,j in combinations(range(2,p),2):
            T=(0,1,i,j)
            if all_cubes(T):
                second(T)
                totals[0]+=1
        for family,fun in enumerate((family1,family2)):
            for i,j in product(range(1,p),repeat=2):
                for T in fun(i,j):
                    if 0 in T or len(set(T))!=4:
                        continue
                    b,g,u,v,z=model(T)
                    assert (u,v,z)==((g,b,0) if family==0 else (b,g,-b%3)),(family,p,T,i,j,b,g,u,v,z)
                    totals[1+3*family]+=1
                    if b or g:
                        continue
                    A,D,C=second(T)
                    totals[2+3*family]+=1
                    good= D or (A-C)%3 if family==0 else A or (D-C)%3
                    if good:
                        totals[3+3*family]+=1
                        if family not in samples:
                            samples[family]=(p,i,j,T,(A,D,C))
    print("Normalized four-tuples passing root-choice and skew checks:",totals[0])
    print("family 1 total, split D, nonzero probe:",totals[1:4])
    print("family 2 total, split D, nonzero probe:",totals[4:7])
    print("Samples",samples)


if __name__=="__main__":
    check()
