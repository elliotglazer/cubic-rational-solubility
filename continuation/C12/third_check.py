"""Third residual digit of split Picard curves by divisor evaluations.

All computations in F_p and an etale quartic F_p-algebra. Run python3 -B.
"""
from itertools import combinations, product
from math import isqrt
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / 'C25'))
import picard_check as pc


def primes(bound):
    sieve = bytearray(b'\1') * (bound + 1)
    for k in range(2, isqrt(bound) + 1):
        if sieve[k]:
            sieve[k*k::k] = bytearray((bound - k*k)//k + 1)
    return [k for k in range(19, bound + 1, 9) if sieve[k]]


def sqrt(a):
    """One square root modulo the current odd prime."""
    if pow(a, (p-1)//2, p) != 1:
        return None
    s, t = 0, p - 1
    while t % 2 == 0:
        s += 1
        t //= 2
    b = next(i for i in range(2, p) if pow(i, (p-1)//2, p) == p-1)
    c, r, x = pow(b, t, p), pow(a, t, p), pow(a, (t+1)//2, p)
    while r != 1:
        l = next(i for i in range(1, s) if pow(r, 2**i, p) == 1)
        b = pow(c, 2**(s-1-l), p)
        s, c, r, x = l, b*b % p, r*b*b % p, x*b % p
    assert x*x % p == a % p
    return x


def candidate_primes(bound, A0=-22, B0=45, C0=-2, D0=7):
    global p
    for p in primes(bound):
        if B0*D0 % p == 0:
            continue
        t = A0*pow(B0,-1,p) % p
        d = sqrt(t*t - 4)
        if not d:
            continue
        a = pow((t+d)*pow(2,-1,p), 3, p)
        h3 = C0**3*pow(D0**3,-1,p) % p
        x, y = (a-h3) % p, a*(1-a*h3) % p
        if x == y or not x*y:
            continue
        labels = tuple(i*pow(x-y, -1, p) % p for i in (x, y, a*x, y*pow(a,-1,p)))
        if any(pow(i-j,(p-1)//3,p) != 1 for i,j in combinations(labels,2)):
            continue
        pc.field(p)
        A, D, C = pc.second(labels)
        assert (A+C)%3 == D == 0
        if A == 0:
            yield labels


def mul(a,b):
    out = [0]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b):
            out[i+j] += x*y
    return [i % p for i in out]


def matdet(m):
    n = len(m)
    m = [row[:] for row in m]
    det = 1
    for i in range(n):
        l = next((j for j in range(i,n) if m[j][i] % p),None)
        if l is None:
            return 0
        if l != i:
            det = -det
            m[l],m[i] = m[i],m[l]
        det = det*m[i][i] % p
        u = pow(m[i][i],-1,p)
        for j in range(i+1,n):
            f = m[j][i]*u % p
            for k in range(i,n):
                m[j][k] = (m[j][k] - f*m[i][k]) % p
    return det


class E:
    """F_p[U] modulo the current monic quartic."""
    def __init__(self, v):
        if isinstance(v,E):
            self.v = v.v
        else:
            v = [v] if isinstance(v,int) else list(v)
            while len(v)>4:
                a = v.pop()
                k = len(v)-4
                for i,y in enumerate(modulus):
                    v[k+i] -= a*y
            self.v = [a % p for a in v] + [0]*(4-len(v))

    def __add__(self, b):
        return E([x+y for x,y in zip(self.v,E(b).v)])
    __radd__ = __add__
    def __neg__(self):
        return E([-i for i in self.v])
    def __sub__(self, b):
        return self + (-E(b))
    def __rsub__(self, b):
        return -self + b
    def __mul__(self, b):
        return E(mul(self.v,E(b).v))
    __rmul__ = __mul__
    def __eq__(self,b):
        return self.v == E(b).v
    def mat(self):
        return [E([0]*j+self.v).v for j in range(4)]
    def norm(self):
        return matdet(self.mat())
    def inv(self):
        m = self.mat()
        det = pow(matdet(m),-1,p)
        y = E([det*matdet(m[:i]+[[1,0,0,0]]+m[i+1:]) for i in range(4)])
        assert y*self == 1
        return y
    def __truediv__(self,b):
        return self*E(b).inv()
    def __pow__(self,n):
        r = E(1)
        b = self
        while n>0:
            if n % 2:
                r *= b
            n //= 2
            b *= b
        return r


class G:
    def __init__(self, labels, shift=(0,0,0)):
        z = pc.zeta
        self.labels = labels
        x,y,u,v = labels
        a,b,c = ((y-x)**2*(y-u)*(y-v) % p, pc.div(u-x,u-y), pc.div(v-x,v-y))
        self.a,self.b,self.c = (pc.roots[d]*pow(z,i,p) % p for d,i in zip((a,b,c),shift))
        g = mul(mul([0,1],[-self.b,1]),mul([-self.c,1],[1,-2,1]))
        self.g = g
        self.gc = [a*pow(z,2*i,p) % p for i,a in enumerate(g)]
        self.ggc = mul(self.g,self.gc)

    def quartic(self):
        # W/3 = Tr(g(R)g(zeta^2 R)^2)/3 - f(U).
        f = mul(mul([0,1],[-pow(self.b,3,p),1]),mul([-pow(self.c,3,p),1],[1,-2,1]))
        q = [(a-b) % p for a,b in zip(mul(self.ggc,self.gc)[::3],f)]
        assert q[0] == 0
        return [d*pow(q[-1],-1,p) % p for d in q[1:5]]

    def Q(self,U,V):
        def fold(poly,i):
            value = E(0)
            for a in reversed(poly[i::3]):
                value = value*U + a
            return value
        return [fold(self.ggc,i) + V*fold(self.g,i) + (V*V if i==0 else 0) for i in range(3)]

    def zeros(self):
        global modulus
        modulus = self.quartic()
        U = E([0,1])
        x,y,u,v = self.labels
        if not E([modulus[1],2*modulus[2],3*modulus[3],4]).norm():
            return
        if not (U*(U-1)*(U-self.b**3)*(U-self.c**3)).norm():
            return
        for i in (1,2):
            if E(self.g[i::3]).norm():
                V = -E(self.ggc[i::3])/E(self.g[i::3])
                assert self.Q(U,V) == [0,0,0]
                assert V**3 == U*(U-self.b**3)*(U-self.c**3)*(U-1)**2
                T = (U*y-x)/(U-1)
                Y = self.a*V/(U-1)**2
                assert Y**3 == (T-x)*(T-y)*(T-u)*(T-v)
                return T,Y

    def evaluate(self,T,Y):
        x,y,_,_ = self.labels
        U = (T-x)/(T-y)
        V = Y*(U-1)**2/self.a
        a,b,c = self.Q(U,V)
        return ((a**3+b**3*U+c**3*U**2-3*a*b*c*U)/V**6).norm()

    def branch(self,t):
        x,y,u,v = self.labels
        z = pc.zeta
        if t in (x,y):
            s = 1 if t==x else 5
            h = 1
            for i in range(3):
                h *= 1 + pow(z,-i,p) + pow(z,2*s+i,p)
            return pc.cc(h)
        a = {u:self.b,v:self.c,None:1}[t]
        def g(r):
            return r*(r-self.b)*(r-self.c)*(r-1)**2 % p
        return pc.cc(pc.div(g(z*z*a),g(z*a)))


shifts = list(product(range(3),repeat=3))


def reading(source, target, exhaustive=False):
    ans = set()
    for i in shifts:
        S = G(source,i)
        zeros = S.zeros()
        if not zeros:
            continue
        for j in shifts:
            F = G(target,j)
            value = F.evaluate(*zeros)
            if not value:
                continue
            ans.add((pc.cc(value)-F.branch(source[2])-F.branch(source[3])-2*F.branch(None)) % 3)
            if not exhaustive:
                return ans.pop()
    assert len(ans)==1, (p,source,target,ans)
    return ans.pop()


def test(labels,exhaustive=False):
    x,y,u,v = labels
    e,t = labels,(u,v,x,y)
    r1,r2 = (x,u,y,v),(y,v,x,u)
    M = [[reading(a,b,exhaustive) for b in (e,t,r1,r2)] for a in (e,t,r1,r2)]
    assert all(M[i][j] == M[j][i] for i,j in combinations(range(4),2)),M
    assert all((a-b-c+d) % 3 == 0 for a,b,c,d in M),M
    kd = sum(a-b for a,b,c,d in M[:2]) % 3
    kr = sum(c+d for a,b,c,d in M[:2]) % 3
    print(p, labels, M, (kd,kr))
    return kd,kr


def example():
    from simple import certify, power_certificate, Q
    t, h = Q(-22,45), Q(-2,7)
    A = t**3 - 3*t
    D = (A-2)*(1+h**3)
    r, d = (h**3*A-2)/D, (1-h**3*A+h**6)/D**2
    assert (r,d) == (Q(473849,148120),Q(8983893465,3510325504))
    L = 4-t-2*h*(t-1)**2/(h+1)**2
    Delta = 3*(4-t*t)
    v = Q(6119,2881)
    assert v**3-3*v == 2*(L*L+Delta)/(L*L-Delta)
    q, m = -6, Q(-67,15435)
    assert (1+h**3-(1-t)*h*h,(1-t)*h*(1-h)) == (m*(q**3-3*q+1),m*3*q*(q-1))
    assert certify(r,d,37) and power_certificate(37,-1,2,359,137)
    for prime,alpha,row in ((61,33,(2,0,2)),(127,59,(0,1,0)),(181,90,(2,0,0))):
        pc.field(prime)
        assert (45*(alpha*alpha+1)+22*alpha) % prime == 0
        a = pow(alpha,3,prime)
        h3 = pc.div(-8,343)
        x,y = (a-h3) % prime, a*(1-a*h3) % prime
        labels = tuple(pc.div(-i,(a-1)**2*(1+h3)) for i in (x,y,a*x,pc.div(y,a)))
        assert pc.model(labels) == (*row,row[0],0)
        print(prime,labels,row)
    labels = next(candidate_primes(14887))
    assert p==14887 and labels==(11750,11749,12838,11020)
    assert test(labels,'--all' in sys.argv)==(1,2)
    assert test(next(candidate_primes(1153,-10,11,2,3)))==(0,0)


if __name__=='__main__':
    example()
