"""Check Hilbert 90 and auxiliary quadrics on the alpha cover."""
from itertools import product


def quad(x,y,u,z,i,j):
    g=z**(i-j)
    X=(x+g*y)*z**j
    Y=-(y+g*x)*z**j
    return X-u*u+u*Y-1+g*g*(X*Y-u)


def F0(x,y,u,s,z):
    A=u**3*y+x
    B=u**3*x+y
    C=u*(y*y-x*x)
    return (A-z*C)*(A-z*z*C)+(B+C)*(A-z*z*C)*s+(B+C)*(B+z*C)*s*s


def verify(p):
    z=next(j for j in range(2,p) if (j*j+j+1)%p==0)
    roots={j**3%p:j for j in range(1,p)}
    inv=lambda j:pow(j,-1,p)
    ct=0
    for i,j in [(1,0),(2,0),(2,1)]:
        g=pow(z,i-j,p)
        c=inv(pow(z,j,p))
        for u in range(1,p):
            x=c*(u**3+g)*inv(u*(1-g*g))%p
            y=-c*(1+g*u**3)*inv(u*(1-g*g))%p
            assert (u**3-1-x**3-y**3)%p==0
            assert (u**3*y+x-z**i*u*(y*y-x*x))%p==0
            assert (u**3*x+y+z**j*u*(y*y-x*x))%p==0
            assert not quad(x,y,u,z,i,j)%p
            for h in range(3):
                if pow(z,h,p)==c:continue
                r=(j-h)%3
                assert not quad(-z**r,z**h*u,u,z,i,j)%p
    for x,y in product(range(1,p),repeat=2):
        u3=(1+x**3+y**3)%p
        if u3 not in roots or (1+x**3)%p==0:continue
        s3=(1+y**3)*inv(1+x**3)%p
        if s3 not in roots or (1-s3*s3)*(1-u3*u3)%p==0:continue
        for i,j in product(range(3),repeat=2):
            u=roots[u3]*pow(z,i,p)%p
            s=roots[s3]*pow(z,j,p)%p
            A=u**3*y+x;B=u**3*x+y;C=u*(y*y-x*x)
            assert not (A**3-B**3*s3-(1+s3)*C**3)%p
            assert not ((1+s)*C*F0(x,y,u,s*z,z)-(A-B*s)*F0(x,y,u,s,z))%p
            qs=[quad(x,y,u,z,h,k)%p for h,k in ((1,0),(2,0),(2,1))]
            assert (not F0(x,y,u,s,z)%p)==(0 in qs)
            ct+=1
    return ct


if __name__=='__main__':
    print(sum(verify(p) for p in [7,13,19,31,37,43,61,67,73,79,97,103,109,127]))
