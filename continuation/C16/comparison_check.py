"""Formal polynomial checks for c16equal.tex.

All positive scalar letters have values in F3. A polynomial is reduced
by X^3=X after every product. Thus a zero difference is an identity
on all assignments, rather than a random sample. This file checks the
cochain algebra independently of geometric, Kummer and PT inputs.
"""
from collections import defaultdict
from itertools import product


class Polynomial:
    __slots__ = ("terms",)

    def __init__(self, terms):
        if isinstance(terms, int):
            terms = {(): terms}
        self.terms = {key: n % 3 for key, n in terms.items() if n % 3}

    @staticmethod
    def convert(value):
        return value if isinstance(value, Polynomial) else Polynomial(value)

    def __add__(self, other):
        out = defaultdict(int, self.terms)
        for key, n in self.convert(other).terms.items():
            out[key] += n
        return Polynomial(out)

    __radd__ = __add__

    def __neg__(self):
        return Polynomial({k: -a for k, a in self.terms.items()})

    def __sub__(self, other):
        return self + (-other)

    def __rsub__(self, other):
        return -self + other

    def __mul__(self, other):
        out = defaultdict(int)
        for x, a in self.terms.items():
            for y, b in self.convert(other).terms.items():
                m = defaultdict(int)
                for j in x + y:
                    m[j] += 1
                key = tuple(sorted(j for j, z in m.items()
                                   for _ in range(1 if z % 2 else 2)))
                out[key] += a * b
        return Polynomial(out)

    __rmul__ = __mul__

    def __pow__(self, n):
        assert n == 2
        return self * self

    def __eq__(self, other):
        return self.terms == self.convert(other).terms

    def __repr__(self):
        return str(self.terms)


def var(name):
    return Polynomial({(name,): 1})


def free(prefix):
    names = "d th mu r0 s m j p q l w z1 z2".split()
    return {letter: var(prefix + "." + letter) for letter in names}


def read(g):
    d, t, r, m = [g[k] for k in ("d", "th", "r0", "m")]
    u = -g["mu"] + d**2
    x = r - m - d*t
    a = g["j"] + g["z1"] + d*(x-r)
    c = g["z2"] - r
    return u, x, a, c


def star(g):
    return (g["mu"]-g["d"]**2, -g["d"])


def changed(g):
    return (-g["mu"]-g["p"], g["s"])


def pair(g, x, y):
    return x[0]*(y[0]-g["d"]*y[1]) + x[1]*y[1]


def combine(g, h):
    d,t,s,m = [g[k] for k in ("d","th","s","m")]
    D,T,S,R = [h[k] for k in ("d","th","s","r0")]
    U,X,_,_ = read(h)
    a,b = star(h)
    xp, yp = changed(h)
    out = {key: g[key]+h[key] for key in g}
    out["m"] += t*D
    out["j"] -= d*R+d*X+t*U-m*D-d**2*T-d*D*T
    out["p"] += d*S
    out["q"] += t*S
    out["l"] += d*h["q"]+t*h["p"]+d*t*S+d*R
    out["w"] -= pair(g,(s,g["p"]),(xp-a,yp-b))
    out["z1"] -= t*(a-d*b)+d*h["z2"]
    out["z2"] -= t*b
    return out


def diff1(function, g, h):
    return function(g)+function(h)-function(combine(g,h))


def diff2(function, g, h, k):
    return (function(h,k)-function(combine(g,h),k)
            +function(g,combine(h,k))-function(g,h))


def cochains(g,h):
    d,t,s,p,q,l = [g[k] for k in ("d","th","s","p","q","l")]
    D,S = h["d"],h["s"]
    _,_,A,C = read(h)
    j0 = (t*h["w"] + pair(g,(t*s,t*p),star(h))
          -pair(g,(s,p),(h["z1"],h["z2"])))
    j1 = d*g["r0"]*S+g["r0"]*h["p"]
    I = pair(g,(q,l),changed(h))-j0-j1
    UD = (pair(g,(s,p),(A+t*D**2,C+t*D))
          +pair(g,(q,l),(-D**2,-D)))
    V = (g["mu"]-d**2)*h["r0"]+d*D*h["r0"]
    return I, UD, V


def total(g,h):
    i,ud,v = cochains(g,h)
    return i-ud+v


def global_checks():
    g,h,k = [free(name) for name in ("g","h","k")]
    d,t,D = g["d"],g["th"],h["d"]
    _,_,_,C = read(h)
    assert diff1(lambda a: read(a)[1],g,h) == d*h["th"]-t*D
    assert diff1(lambda a: read(a)[2],g,h) == d*C-t*D**2+d*t*D
    assert diff1(lambda a: read(a)[3],g,h) == -t*D
    assert combine(combine(g,h),k) == combine(g,combine(h,k))
    assert diff2(lambda a,b: cochains(a,b)[0],g,h,k) == 0
    for j in [1,2]:
        assert diff2(lambda a,b: cochains(a,b)[j],g,h,k) == d*h["r0"]*k["d"]
    assert diff2(total,g,h,k) == 0
    print("Global tensor, dual, reference error and closed comparison verified.")


def local_checks():
    c, t0 = var("frame"), var("torsion")
    g,h = free("g"),free("h")
    # A common frame acts on D3 by 1 - c lambda + c^2 lambda^2/2.
    # The local fourth coordinate is V_z + c d theta.
    def local(a, frame):
        d,t,r = a["d"],a["th"],a["r0"]
        u = -a["mu"]+d**2
        return dict(a, s=Polynomial(0), p=frame*d, q=frame*t-r+t0*d,
                    l=a["l"]+frame*d*t,
                    w=2*frame*d**2-2*(-frame*u+2*frame**2*d))

    a,b = local(g,0),local(h,0)
    d,D,r,R,M = a["d"],b["d"],a["r0"],b["r0"],a["mu"]
    Vy = r-t0*d
    localD = ((M-d**2)*R+d*D*R + Vy*(b["mu"]-D**2)
              +d*Vy*D+a["l"]*D)
    assert total(a,b) == localD
    def correction(h):
        return c*(h["z1"]-read(h)[2]-t0*h["d"]**2)
    framed = total(local(g,c),local(h,c))
    assert framed-localD == diff1(correction,a,b)
    assert combine(a,b)["l"] == a["l"]+b["l"]+t0*d*D
    localI = (t0*(M-d**2)*D+t0*d*(b["mu"]-D**2)+t0*d**2*D
              +d*b["l"]-t0*d*D**2)
    def primitive(g):
        return (g["d"]**2-g["mu"])*g["r0"]-g["d"]*g["l"]
    residual = t0*(M*D + d*D**2 + d**2*D)
    assert localD+localI == residual+diff1(primitive,a,b)
    def centered(a):
        return (a+1)%3-1
    for x,y in product((-1,0,1), repeat=2):
        carry = (x+y-centered(x+y))//3
        assert (x*y**2+x**2*y+carry)%3 == 0
    print("Tame local formula, common frames, simultaneous sum and carry verified.")


if __name__ == "__main__":
    global_checks()
    local_checks()
