"""Finite specialization checks of mordell.md. Identities also proved by factorization in the memo."""
from random import Random


def samples(n=160, p=1009):
    z = next(i for i in range(2,p) if (i*i+i+1)%p == 0)
    r = Random(20261222)
    d = z-z*z
    inv = lambda x: pow(x,-1,p)
    V = lambda u: (u+inv(u))%p
    cubes = {pow(a,3,p):a for a in range(1,p)}
    def cls(x):
        assert x%p
        return pow(x,(p-1)//3,p)
    def coeff(F,G):
        return (-z*F-z*z*G)*F*G%p
    def rc(u,s):
        return (u**3-s**3)*(u**3*s**3-1)*inv(u**3*(s**3+1)**2)%p
    def B(u,s):
        return z*(u-z*s)*(u*s-z*z)*(s+z*z)*inv((u-z*z*s)*(u*s-z)*(s+z))%p
    def kap(x,y):
        return cls(-z*z*(x+z*y)*inv(x+z*z*y))
    for _ in range(n):
        while True:
            u,s = r.randrange(1,p),r.randrange(1,p)
            if pow(u,6,p)==1 or pow(s,6,p)==1:continue
            R = rc(u,s)
            if R not in cubes:continue
            break
        w,T = cubes[R],s**3
        M = (T-1)%p
        alpha = cls((1+T)*inv(u**3-T))
        beta_neg = cls(B(u,s))
        rho = (1+u**3)*inv((1+u)**3*(1+T))%p
        pts=[]
        for i in range(3):
            x = u*z**i%p
            v = V(x)
            X = (T*v+1)*inv((1+T)*w)%p
            Y = -s*(v+T)*inv((1+T)*w)%p
            pts.append((X,Y))
            assert (X**3+Y**3-M)%p==0
            assert (X+s*s*Y)*w%p == -M%p
            assert (-(s**4*X+Y)*inv(s*(X+s*s*Y))-v)%p==0
            assert kap(X,Y)*kap(s,-1)%p==cls(B(x,s))==beta_neg*alpha**i%p
            assert cls((2-v)*inv(3*(2+v))) != 0
            # Direct point on M+rho from C14
            F = z*z*(x**3-T)*inv((1+x)**3)%p
            G = z*(1-T*x**3)*inv((1+x)**3)%p
            assert cls(-z*z*F*inv(G))==alpha and cls(coeff(F,G))==cls(M*rho)
            # Direct point on M'' for -beta+i*alpha
            F = z*(s*v-z*s*s-z*z)*(s+z*z)%p
            G = z*z*(s*v-z*z*s*s-z)*(s+z)%p
            assert cls(-z*z*F*inv(G))==cls(B(x,s))
            if coeff(F,G):
                assert cls(coeff(F,G))==cls((s*v+2*s*s-3*s+2)*inv(s*v-s*s-1))
        yield p,z,u,s,w,alpha,beta_neg,M,rho


if __name__=='__main__':
    print(sum(1 for p in (1009,20011,40009) for _ in samples(200,p)), 'specializations')
