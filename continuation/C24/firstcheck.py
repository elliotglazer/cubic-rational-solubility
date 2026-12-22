"""Finite checks for the scalar dimension and common-subspace argument, C24."""
from fractions import Fraction
from itertools import product
from math import prod

def qpow(exponent):
    return Fraction(3) ** exponent

def avoidance_bound(gaps):
    b = 5
    p = prod(prod(1 - qpow(-j) for j in range(g + 1, g + b + 1)) for g in gaps)
    initial_failure = 3 * qpow(-b) / 2
    # Three first row spaces, each dimension <= v+4.
    # Codim 30 at start and 28 after restriction by two equations.
    def relation_failure(delta):
        return 3 * qpow(4 - delta + b) + qpow(12 - delta + 2*b)
    lower = p - initial_failure - relation_failure(30)
    upper = p + relation_failure(28)
    net = lower - upper/2 - 2*qpow(-6)
    assert p > Fraction(1,8)
    assert net > Fraction(1,20)
    return float(p), float(lower), float(upper), float(net)

def add(x,y):
    return tuple((i+j)%3 for i,j in zip(x,y))

def sub(x,y):
    return tuple((i-j)%3 for i,j in zip(x,y))

def span(generators):
    result = set()
    for coeffs in product(range(3), repeat=len(generators)):
        result.add(tuple(sum(c*g[j] for c,g in zip(coeffs,generators))%3
                         for j in range(len(generators[0]))))
    return result

def test_wild_tuple():
    d,ell,theta,w = (tuple(int(i==j) for i in range(4)) for j in range(4))
    U, V, M = span([d,ell]), span([theta,w]), span([d,theta])
    for label, K1,K2,Ke,KR in [('negative',U,M,V,M),('positive',M,V,U,M)]:
        rs = {sub(e,a) for a,e in product(K1,Ke) if sub(a,sub(e,a)) in K2}
        assert rs == KR
        print('  Split wild',label,'(5) has', len(rs),'allowed r values')

def test_witness():
    # Cochains of Section 7 in the convention d f(g,h) = f(g)+f(h)-f(gh).
    def dv(g,h):
        d,tau,theta,s=g
        return (-tau*h[2]-d*h[3]-theta*h[0])%3
    def dk(g,h):
        return (-(g[1]-g[0])*h[2])%3
    def comm(f,g,h):
        return (f(h,g)-f(g,h))%3
    g,h=(1,-1,0,0),(0,0,1,-1)
    assert comm(dv,g,h)==0 and comm(dk,g,h)!=0
    print('  Commutator readings on v, k2:',comm(dv,g,h),comm(dk,g,h))
    # Retain arbitrary nonzero theta row, annihilate s-theta, choose an invertible complement.
    count=0
    for a,b,c in product(range(3),repeat=3):
        if (a,b,c)==(0,0,0): continue
        assert any((a*x-b*y+c*z)%3 for x,y,z in product(range(3),repeat=3))
        count+=1
    print('  Rank-four completions for all',count,'nonzero theta rows')

def test_indices():
    e=27
    grades=[j for j in range(1,3*e//2+1) if j%3]
    kpi=1+sum(j%3==1 for j in grades)
    kpi2=1+sum(j%3==2 for j in grades)
    kone=sum(4*j>3*e for j in grades)
    assert (kpi,kpi2,kone)==(15,14,13)
    print('  Wild elliptic dimensions:',kpi,kpi2,kone)
    count=0
    for m,c0 in product((1,5),range(-100,101)):
        diff=1+3*m-c0
        a=6+max(-diff,0)
        b=6+max(diff,0)
        assert c0-3*m-a+b==1
        for h in [7,20,200]:
            k1=h+1; k2=k1-m; kf=2*k1+1; kr=k1-m
            assert (k1-h,k2-h,kf-2*h,kr-h)==(1,1-m,3,1-m)
            gs=[(h-2)-(k-dimAperp-dimBint) for k,dimAperp,dimBint in
                [(k1,1,2),(k2,1 if m==1 else 0,1),(kr,0,2)]]
            assert gs==[0,0 if m==1 else 3,m-1]
            count+=1
    print('  Checked',count,'index and dimension assignments')

if __name__=='__main__':
    test_indices()
    test_wild_tuple()
    test_witness()
    for gaps in ((0,0,0),(0,3,4)):
        print('  Gaps',gaps,'p5, lower, upper, net bound:',avoidance_bound(gaps))
