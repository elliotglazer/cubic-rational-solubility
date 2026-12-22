"""Integer/rational finite certificate for the angular mass inequalities."""
from fractions import Fraction as F
from math import isqrt, factorial
from functools import lru_cache

D = 10**11
rt2 = isqrt(2*D*D)
pi = F(3141592653589793,10**15)
# cos(pi*j/288), rounded to within 2/D using the Taylor polynomial.
def cosine(j):
    k = (j+288)%576-288
    x = (pi*F(k,288))**2
    return int(D*sum((-x)**i/factorial(2*i) for i in range(21)))

def angular():
    ct = [cosine(i) for i in range(576)]
    pairs = []
    for b in range(0,576,3):
        for v in range(0,576,6):
            pairs.append(tuple(ct[(v+j*b)%576] for j in range(3))
                         +tuple(ct[(2*v+j*b)%576] for j in range(5)))
    def coeff(t):
        x,y = ct[t]**3,ct[144-t]**3
        return (D*x*x,5*rt2*x*y,-D*y*y,
                D*x**4//4,11*rt2*x**3*y//2,33*D*x*x*y*y//2,
                -11*rt2*x*y**3//8,7*D*y**4//16)
    lowP,hiP,lowG,hiG = -100001*D**8,100001*D**8,-143751*D**14,75001*D**14
    for s in range(145):
        a,b,c,d,e,f,g,h=coeff(s)
        for i,j,k,l,m,n,o,p in pairs:
            P=a*i+b*j+c*k
            G=P*D**6-(d*l+e*m+f*n+g*o+h*p)
            assert lowP <= 100000*P <= hiP
            assert lowG <= 100000*G <= hiG
    print("angular grid verified")

def root_up(x):
    return F(1+isqrt(x.numerator*D**2//x.denominator),D)

def sq(j):
    return F(j,j+200)

@lru_cache(None)
def nodes(i):
    x = F(i,2000)
    A = (1+x*x)**(-3)
    return x, A

def cap(j):
    """Lower bound at q in ((j-1)/100,j/100]."""
    l = F(21427,100000)
    R = sq(j)
    assert R < (1-l)/(1+l)
    bound = F(1)
    for i in range(1001):
        x,hi = nodes(i)
        s2 = 1/(1+x*x)
        z = (1+R*s2-l*(1-R))**2/(4*R*s2)
        if z > 1:
            break
        assert i < 1000 and z > F(94,100)
        T = 32*z**3-48*z*z+18*z-1
        assert 0 < T <= 1
        x1,lo=nodes(i+1)
        t = x1**3
        if j<=210:
            B = lo*T-hi*t*(5*F(rt2+1,D)+t)
        else:
            R2 = max(50+F(121,2)*a*a-110*a*T for a in (lo,hi))
            B = (lo*T-lo*lo*(2*T*T-1)/4
                 -hi*t*(root_up(R2)+t*(1+F(33,2)*hi)
                       +hi*t*t*(F(11,8)*F(rt2+1,D)+F(7,16)*t)))
        bound = min(bound,B)
    assert i < 1000
    return F(int(100000*bound),100000)

def radial():
    reserve = F(59,1000)
    assert (1-reserve)*F(668,100)>F(44,7)
    jj = range(145,336)
    weights={}
    for j in jj:
        p = cap(j)
        assert p > 0
        L = (1 if j<=210 else F(23,16))+F(1,100)
        b = F(int(D*(1-reserve)/(L+p)),D)
        a = F(int(D*(reserve+b*p)),D)
        weights[j]=a,b
        assert a+b*L <= 1 and a-b*p <= reserve
    def loss(j,r):
        a,b = weights[j]
        return b*(F(101,100)*r-(0 if j<=210 else r*r/4))-a
    assert sum(max(0,loss(j,F(1))) for j in jj)<144
    total = (144+sum(weights[j][0] for j in jj))/100
    assert total > F(201,100)
    worst = F(0)
    for i in jj:
        # Upper sum for the integral starting anywhere in bin i.
        e = max(0,loss(i,F(1)))+sum(loss(j,(sq(i)/sq(j-1))**3)
                                    for j in range(i+1,336))
        worst=max(worst,e/(i-1))
    assert worst < reserve
    print("radial bounds verified",float(total),float(worst))

if __name__=='__main__':
    if not __debug__:
        raise RuntimeError("Assertions must be enabled")
    angular()
    radial()
