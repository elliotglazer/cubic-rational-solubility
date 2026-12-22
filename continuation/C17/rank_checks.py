"""Exact invariants in Z[lambda]/(lambda^3+4) for Section 10."""
class Ring:
    def __init__(self,n):
        self.v=n if isinstance(n,tuple) else (n,0,0)
    def __add__(self,o):
        if not isinstance(o,Ring): o=Ring(o)
        return Ring(tuple(x+y for x,y in zip(self.v,o.v)))
    def __mul__(self,o):
        if not isinstance(o,Ring): o=Ring(o)
        a,b,c=self.v;x,y,z=o.v
        return Ring((a*x-4*(b*z+c*y),a*y+b*x-4*c*z,a*z+b*y+c*x))
    __radd__=__add__
    __rmul__=__mul__
    def __neg__(self):return self*(-1)
    def __sub__(self,o):return self+(-o)
    def __rsub__(self,o):return o+(-self)
    def __pow__(self,n): return self*(self**(n-1)) if n else Ring(1)
lam=Ring((0,1,0))
n=0
for d in range(-15,16):
    a=-3*d*d*lam**2
    b=-16*d
    c=54*d*d*lam**2
    h=(144+48*lam**2)*d
    e=64+81*d*d*lam**2
    for z in range(-10,11):
        disc=(3*d*lam*(3-z*z))**2+4*(4+3*d*lam**2*z)*(4-d*z**3+9*d*z)
        assert disc.v==(a*z**4+b*z**3+c*z*z+h*z+e).v
    I=12*a*e-3*b*h+c*c
    J=72*a*c*e-27*a*h*h-27*b*b*e+9*b*c*h-2*c**3
    u=27*d*d
    K=u*u-4*u+16
    assert I.v==(6912*d*d,0,0)
    assert J.v==(-27648*d*d*K,0,0), (J.v,d,K)
    assert K*K-1728*d*d==(u-4)*(u**3-4*u*u+32*u-64)
    n+=1
print('quartic coefficients, invariants, discriminant', n, 'parameters and', 21*n, 'substitutions')
for n in range(1,16,2):
    H=1-27*n*n+729*n**4
    for z in range(1,16,2):
        assert (z**4-18*n*n*z*z+8*n*n*H*z-27*n**4)%8==4
print('2-adic torsion exclusions mod 8',64)
