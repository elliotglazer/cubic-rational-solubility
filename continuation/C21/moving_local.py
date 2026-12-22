"""Auxiliary local tests for the moving family in Y coordinates."""
from fractions import Fraction as F
from moving_checks import data, divmodp

def vp(x,p=3):
    if not x:return 100000
    if isinstance(x,F):return vp(x.numerator,p)-vp(x.denominator,p)
    i=0
    while x%p==0:x//=p;i+=1
    return i

def red(x,m):
    return x.numerator*pow(x.denominator,-1,m)%m

def unit(x,p=3,e=2):
    return red(x/F(p)**vp(x,p),p**e) if x else 0

def root(x,p=3,N=50):
    v=vp(x,p)
    if v%2:raise ValueError()
    t=red(x/F(p)**v,p**N)
    z=next((i for i in range(1,p) if (i*i-t)%p==0),None)
    if not z:raise ValueError()
    for i in range(2,N+1):
        z=(z+(t-z*z)*pow(2*z,-1,p**i))%p**i
    return z*F(p)**(v//2)

def constants(h,p=3,sgn=1):
    H=h**3
    D,M=9-8*H,1-8*H
    P=63-120*H+64*H*H
    r=root(M*D,p)*sgn
    s=(5-8*H+r)/4
    rho=2*s-1
    d=9*(1-H)*(3-8*H)*r/P
    C= -D*(9+33*H-56*H**2)/P
    g=P/M
    gd=(81+D*(3-8*H)**2)*M/(8*P*d)
    return (1+C/d)/2,(1-C/d)/2,g,gd,d,rho

def factors(c,Y):
    A,B,g,gd,d,rho=c
    Z=A*Y**4*(Y**2-3*Y-3*g)+((B-A)*(1-3*(g+1))+gd*(g+1)**2)*Y**3+B*g*g*(-3*Y**2+3*Y+g)
    L=A*Y**3+B*g*g
    N=A*Y**3-B*g
    S=Y*L+g*N
    return L,N,Z,S

def fiber(c,Y):
    A,B,g,gd,d,rho=c
    L,N,Z,S=factors(c,Y)
    return -g*L*N*Z/S**3, A*A*L/(B*B*g*g*N)

def verify():
    count=0
    for p in (31,43,61,67,79,97,103):
        for h in range(1,p):
            f=data(p,h)
            if not f:continue
            c=constants(F(h),p);A,B,g,gd,d,rho=c
            if not red(d,p):continue
            # data() chooses its own d sign. Match the root in constants().
            f=data(p,h,alpha0=red(A*d,p))
            t=red(B/A,p);gp=red(g,p)
            D=[t*gp**3,3*t*gp**2,-3*t*gp**2,red(((B-A)*(1-3*(g+1))+gd*(g+1)**2)/A,p),-3*gp,-3,1]
            _,rem=divmodp([i%p for i in D],[t*gp**2%p,0,0,1],p)
            assert len(rem)==2 and rem[1]==(3*t*gp**2*(gp+1))%p
            for y in [1,3,7,9,11]:
                Y=F(y);u=A*Y/g
                l,n,z,S=factors(c,Y)
                q=f(red(u,p))
                test=[A*l/(B*g*g),B*n*u**3/(A*Y**3),-z*u**3/(d*(g+1)*Y)**3,-S*u**2/(d*(g+1)*g*Y**2)]
                assert q[:4]==tuple(red(x,p) for x in test)
                if q[3]*q[1]:
                    m,w=fiber(c,Y)
                    assert red(m,p)==(1-q[4]*pow(q[3],-3,p))%p
                    assert red(w,p)==(q[0]*pow(q[1],-1,p)*red(u/Y,p)**3)%p
                count+=1
    print('Verified',count,'fibres, including sextic remainders.')

def scan():
    for h in (3,6,9,18,27,54,81,-3,-9):
        c=constants(F(h));A,B,g,gd,d,rho=c
        print('h',h,'A,B,g,rho',[(vp(x),unit(x)) for x in (A,B,g,rho)])
        for j in range(-vp(h),4):
            rows={}
            for k in [1,2,4,5,7,8]:
                Y=F(3)**j*k
                m,w=fiber(c,Y)
                key=(vp(m),unit(m),vp(w)%3,unit(w),vp(1-m))
                rows[key]=rows.get(key,[])+[k]
            print(j,rows)

if __name__=='__main__':
    verify();scan()
