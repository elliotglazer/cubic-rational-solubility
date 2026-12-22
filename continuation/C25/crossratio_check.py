"""Verify the exact rational function identity and all shifts on split points."""
from itertools import product
import picard_check as p

def run():
    count=0
    for prime in (7,13,19,31,37,43,61,67,73,79,97):
        p.field(prime)
        z=p.zeta
        def f(v):
            return p.div(1-z*z*v,1-z*v)
        for X,H in product(range(1,prime),repeat=2):
            A=(1-X**3)%prime
            B=(X**3-H**3)%prime
            if not A*B: continue
            Y0=p.roots.get((1-B)%prime)
            if not Y0:continue
            for r in range(3):
                Y=Y0*pow(z,r,prime)%prime
                B1=X+Y-z*(H+1)
                B2=X+Y-z*z*(H+1)
                if (B1*B2)%prime==0:continue
                a,b,c,d=(p.div(h,x) for h,x in ((H,X),(H,Y),(1,X),(1,Y)))
                w=p.div(H,X*Y)
                assert p.div(f(w),f(a)*f(b)*f(c)*f(d))==pow(p.div(B1,B2),3,prime)
                D=p.phi(w)+p.phi(a)+p.phi(b)
                R=p.phi(b)+p.phi(c)-p.phi(a)-p.phi(d)
                for j,l in product(range(3),repeat=2):
                    i,k=(l-j)%3,(l+j)%3
                    F=p.div((X-z**(i+2)*H)*(X-z**(k+1)),(X-z**(i+1)*H)*(X-z**(k+2)))
                    assert (p.cc(F)-D-R+l*p.cc(p.div(A,B))+j*p.cc(A*B))%3==0
                count+=1
    print("Four-factor identities",count,"shifted cross-ratio tests",count*9)

if __name__=='__main__':
    run()
