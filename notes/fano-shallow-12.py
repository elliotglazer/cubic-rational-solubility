"""Directed integer check for sections 5-6 of fano-shallow-12.md."""
from math import isqrt

D = 10**16

def ceildiv(a, b):
    return -(-a//b)

class I:
    def __init__(self, a, b=None):
        if b is None:
            assert type(a) is int
            a = b = D*a
        assert a <= b
        self.a, self.b = a, b

    def __neg__(x):
        return I(-x.b, -x.a)

    def __add__(x, y):
        y = iv(y)
        return I(x.a+y.a, x.b+y.b)

    __radd__ = __add__

    def __sub__(x, y):
        return x + (-iv(y))

    def __rsub__(x, y):
        return iv(y) + (-x)

    def __mul__(x, y):
        y = iv(y)
        V = (x.a*y.a, x.a*y.b, x.b*y.a, x.b*y.b)
        return I(min(V)//D, ceildiv(max(V), D))

    __rmul__ = __mul__

    def __truediv__(x, y):
        y = iv(y)
        assert y.a > 0
        return x * I(D*D//y.b, ceildiv(D*D, y.a))

    def __rtruediv__(x, y):
        return iv(y) / x

    def __pow__(x, n):
        assert type(n) is int and n >= 0
        if n == 0: return I(1)
        y = x**(n//2)
        return y*y*x if n%2 else y*y

    def sqrt(x):
        assert x.a >= 0
        return I(isqrt(x.a*D), isqrt(x.b*D)+1)

def iv(x):
    return x if isinstance(x, I) else I(x)

PI = I(31415926535897932, 31415926535897933)
def cos(x):
    # Through the term of degree 24. Next term at 1.6 is below 1e-20.
    assert 0 <= x.a <= x.b <= 16*D//10
    y = x*x
    z = I(1)
    for k in range(24, 0, -2):
        z = 1 - y*z / (k*(k-1))
    return z + I(-1, 1)

def acos_up(x):
    # For the inequalities below only a milliradian fraction is needed.
    # Return a point bound in radians with denominator 10^6.
    if x.a >= D: return I(0)
    assert x.a >= -100
    l, u = 0, 1570800
    while l+1 < u:
        m = (l+u)//2
        c = cos(I(m)/10**6)
        if c.b <= x.a:
            u = m
        else:
            l = m
    assert cos(I(u)/10**6).b <= x.a
    return I(u)/10**6

def r2(t):
    # t in tenths
    return I(t)/(t+20)

def cap(N, j):
    # Interval ((j-1)/10, j/10]. Return beta upper, nu lower.
    a2 = I(N)/(N-1)
    k2 = I(123)/(20*(N-1))
    rR = r2(j)
    v = (a2-rR-k2*(1-rR)) / (2*(rR*k2*(1-rR)).sqrt())
    if v.a >= D:
        return I(0), I(1)
    nu = 1 - acos_up(v)/PI
    assert nu.a > D//2
    # beta maximized at r^2=(a^2-k^2)/(1+k^2), clipped to the interval
    z = (a2-k2)/(1+k2)
    left = r2(j-1)
    r = I(max(left.a, min(z.a,rR.a)), max(left.b,min(z.b,rR.b)))
    ang = acos_up((a2+r-k2*(1-r))/(2*(r*a2).sqrt()))
    return ang, nu

def B(j, b, r):
    if b.b == 0: return I(0)
    if r.b >= D: return I(1)
    c = cos(j*b)
    s = (1-c*c).sqrt()
    x = (1-r**j)*c
    y = (1+r**j)*s
    return 2*acos_up(x/(x*x+y*y).sqrt())/PI

L = [I(0) for _ in range(7)]
mean = I(103)/10
for j in range(1, 104):
    (a,h),(b,k),(c,e) = [cap(n,j) for n in (61,97,109)]
    assert a.b < 94*D//1000 and b.b < 51*D//1000 and c.b < 38*D//1000
    if j <= 40:
        assert a.b == b.b == c.b == 0
        continue
    mean -= 6*(a/h+b/k+c/e)/(10*PI)
    for g in range(4, 11):
        if j <= g*10: continue
        r = (r2(10*g+10)/r2(j-1)).sqrt()
        if r.b >= D: r = I(1)
        v = ((B(3,a,r)+B(3,a,r*928/1000))/h
             + (B(3,b,r)+B(3,b,r*867/1000))/k
             + B(6,c,r)/e)/2 - 1
        L[g-4] += I(0,max(0,v.b))/10

print('central mean lower, thousandths', mean.a*1000//D)
print('deficit uppers, thousandths', [ceildiv(v.b*1000,D) for v in L])
assert mean.a > 881*D//100
assert all(v.b < (j+4)*D//2 for j,v in enumerate(L))

