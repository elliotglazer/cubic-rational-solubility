"""Independent checks for C17/classification.tex. Only exact finite arithmetic."""
from collections import Counter
from itertools import product
from math import gcd, isqrt, prod


def triadic_checks():
    # Norm for the Eisenstein cubic pi^3=b*pi^2-b computed by multiplication.
    count=0
    for b in [3,6]:
        for a,c,e in product(range(9),repeat=3):
            if a%3==0:continue
            p=(a,c,e)
            def step(v):
                return (-b*v[2],v[0],v[1]+b*v[2])
            q=step(p);r=step(q)
            det=sum(p[i]*(q[i-2]*r[i-1]-q[i-1]*r[i-2]) for i in range(3))
            assert (det-a**3)%9==0
            count+=1
    print("Triadic Eisenstein norm units",count)
    count=0
    # At v_3(d)=0 take the two square roots of 4−27d² modulo 3^7.
    for d in range(1,3**4):
        if not d%3:continue
        p3=3**7
        delta=[t for t in range(p3) if not (t*t-4+27*d*d)%p3]
        assert len(delta)==2
        def order(z):
            n=0
            assert z
            while z%3==0:
                n+=1;z//=3
            return n
        contents=[]
        for D in delta:
            ve=2-order(D+2)
            contents.append(min(ve,order(D+4),1))
        assert sorted(contents)==[-1,1]
        count+=1
    print("Triadic unit parameters with horizontal contents −1,+1",count)
    count=Counter()
    for a in range(1,3**5):
        if a%3==0:continue
        inv=lambda x:pow(x,-1,3**5)
        rho=-(1+3*inv(a*a))*inv(4)
        assert (rho+1)%9==0
        good=[]
        for z in range(3):
            xs=[x for x in range(3**4) if (x**3-rho+81*a*z**3)%3**5==0]
            assert len(xs)==1
            x=xs[0]
            if ((inv(a)+6*z)*inv(1+2*x)+inv(a))%9==0:good.append(z)
        assert len(good)==1
        count[2]+=1
        x=-inv(a)
        rho=-(1+27*inv(a*a))*inv(4)
        roots=[s for s in range(9) if not (s+2*x)%3 and not (rho*s*(s*s-1)-inv(a)-x**3)%9]
        assert len(roots)==1
        s=roots[0]
        assert s%3
        r=(s+2*x-3*inv(a))*inv(1-9*s*inv(a))%9
        assert r in {0,3*inv(a)%9,-3*inv(a)%9}
        count[3]+=1
        rho=-(1+3**5*inv(a*a))*inv(4)
        good=[]
        for X in range(3):
            roots=[s for s in range(9) if s%3==0 and not (rho*s*(s*s-1)-3*inv(a)-(3*X)**3)%9]
            assert len(roots)==1 and (roots[0]-3*inv(a))%9==0
            if (roots[0]+6*X-9*inv(a))%9==0:good.append(X)
        assert len(good)==1
        count[4]+=1
    print("Small negative orders −n by n",dict(count))


def explicit_tritangent_checks():
    count=0
    for p in [7,11,13,17,19,23,29,31,37,41,43,47,53,59,61,67,71,73,79,83,89,97]:
        for v in range(p):
            d=(v-v**3)%p
            if not d:continue
            for w in range(p):
                y=(-v-w)%p
                if len({v,w,y})!=3 or (w**3-w+d)%p:continue
                D=(w-y)*(3*v*v-1)%p
                assert (D*D-4+27*d*d)%p==0
                e=9*d*pow(D+2,-1,p)%p
                a,b,c=[(D+4-2*e*x-6*x*x)*pow(3*D,-1,p)%p for x in (v,w,y)]
                assert (a+b+c-1)%p==0
                assert (b*(v-1)-c*(v+1))%p==0
                assert (3*v*a-3*(v-1)*b-e)%p==0
                count+=1
    print("Ordered tritangent and trace identities",count)


def f2(x,y,p):
    return (x%p,y%p)


def multiply(z,w,p):
    return f2(z[0]*w[0]-3*z[1]*w[1],z[0]*w[1]+z[1]*w[0],p)


def cube_reading_inert(z,p):
    a=(1,0)
    n=(p*p-1)//3
    while n:
        if n&1:a=multiply(z,a,p)
        z=multiply(z,z,p)
        n>>=1
    return a


def cone_checks():
    # q=2, coordinates S',T=(1,0),(0,1),(1,1) and Z=0.
    # W=S'+Z+(1+zeta)T in F4 recovers each nonzero element.
    assert {(s^t,t) for s,t in [(1,0),(0,1),(1,1)]}=={(1,0),(1,1),(0,1)}
    count=Counter({2:1})
    for p in range(5,352):
        if any(p%d==0 for d in range(2,isqrt(p)+1)):continue
        div=lambda a,b:a*pow(b,-1,p)%p
        # Coordinates (s,t,z) on 27s(s²-t²)+4z³=0. Set t=1 or s=1,t=0.
        pts=[]
        for s,t in [(s,1) for s in range(p)]+[(1,0)]:
            pts.extend((s,t,z) for z in range(p) if not (27*s*(s*s-t*t)+4*z**3)%p)
        if p%3==2:
            readings={cube_reading_inert(f2(t,s+div(2*z,3),p),p) for s,t,z in pts}
            assert len(readings)==3 and (0,0) not in readings
        else:
            lam=next(i for i in range(p) if not (i*i+3)%p)
            read=lambda z:pow(z,(p-1)//3,p)
            readings=set()
            for s,t,z in pts:
                # Replace the vanishing linear factor by its leading unit in a
                # local parameter, using the residual plane cubic equation.
                h=[s,(s-t)%p,(s+t)%p]
                if 0 in h:
                    idx=h.index(0)
                    h[idx]=div(-4,27*prod(v for v in h if v))
                W=(t+lam*s+div(2*lam*z,3))%p
                if not W:
                    assert (s,t,z)==(s,lam*s%p,-3*s%p)
                    W=div(4,54*s*t)
                assert W and all(h)
                readings.add((read(div(h[1],h[2])),read(div(W,h[0]))))
            assert len(readings)==9, (p,len(readings))
        count[p%3]+=1
    print("Cone evaluation surjections, by q mod 3",dict(count))


def count_checks():
    bound=10**6
    mu=[1]*(bound+1)
    composite=bytearray(bound+1)
    for p in range(2,bound+1):
        if composite[p]:continue
        for n in range(p,bound+1,p):
            mu[n]=-mu[n]
            if n>p:composite[n]=1
        for n in range(p*p,bound+1,p*p):mu[n]=0
    f=lambda n:n-n//3
    for B in [100,1000,10000,100000,1000000]:
        Y=next(k for k in range(1,B+1) if k**3>B)-1
        total=sum(mu[m]*(B//m)**2 for m in range(1,B+1))
        local=sum(mu[m]*f(B//m)*f(B//(3*m)) for m in range(1,B+1) if m%3)
        brauer=sum(mu[m]*f(B//m)*f(Y//m) for m in range(1,Y+1) if m%3)
        if B<=1000:
            assert local==sum(1 for a in range(1,B+1) for b in range(1,B+1)
                              if gcd(a,b)==1 and b%3==0 and b%9!=0)
            assert brauer==sum(1 for a in range(1,B+1) for t in range(1,Y+1)
                               if gcd(a,t)==1 and a*t%3)
        print("B=%d primitive=%d local=%d BM=%d local/primitive=%.6f BM*B/(Y*primitive)=%.6f"%
              (B,total,local,brauer,local/total,brauer*B/(Y*total)))


if __name__=="__main__":
    triadic_checks()
    explicit_tritangent_checks()
    cone_checks()
    count_checks()
