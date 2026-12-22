from five_b7 import Rmat,K
from five_pen_exact import fjZ
from five_b8_enum import *
def fromK(A,p):
    z=prime_z(p)
    return [trim([((u.a+z*u.b) if type(u)==K else u)%p for u in w]) for w in A]
def tau(A,s,p):
    return trim([val([a[i] if i<len(a) else 0 for a in A],s,p) for i in range(17)])
def simple(h,p):
    v=sqrfree(h,p);g=gcd(h,der(h,p),p)
    return len(v)-len(gcd(v,g,p))
def simpleother(A,alpha,p):
    R=trim([val(a,alpha,p) for a in A])
    V=trim([val(der(a,p),alpha,p) for a in A])
    w,f=extract(R,p)
    g=gcd(f,der(f,p),p)
    print('t',alpha,w,'residual degree',len(f)-1,'gcd',len(g)-1,'sqfree',len(sqrfree(g,p))-1,'intersection derivative',len(gcd(g,V,p))-1,'simple',simple(f,p))
def localA(p):
    A=fromK(fjZ(),p)
    for s in [0,1,-1]:
        w=tau(A,s,p)
        print('A at',s,'degree',len(w)-1,'orders',extract(w,p)[0],'simple',simple(w,p))
    for a in [0,1]:simpleother(A,a,p)
def localB(p):
    for rho in (K(1),K(0,1)):
        W=Rmat(rho);A=fromK(W,p)
        for s in [1,-1]:
            r=[]
            for j in range(7):
                w=sum(comb(i,j)*s**(i-j)*(A[i][6-j] if len(A[i])>6-j else 0) for i in range(j,25))%p
                r.append(w)
            print(rho,s,'leading',r,'simple',simple(r,p))
        simpleother(A,0,p)
if __name__=='__main__':localA(97);localB(97)
