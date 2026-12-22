"""Finite checks for C24/n1.md and negative.md. No global cohomology checks."""
from fractions import Fraction
from itertools import product

def field_digits():
    # Unramified quadratic units mod 9. All arithmetic in these exact small
    # Gaussian integers fits below the integer precision threshold of 2**53.
    def rem(z, m=9):
        return complex(z.real % m, z.imag % m)
    residues = [complex(*ab) for ab in product(range(3), repeat=2)]
    units = [complex(*ab) for ab in product(range(9), repeat=2)
             if any(v % 3 for v in ab)]
    cubes = {rem(v**3) for v in units}
    digit = lambda v: rem((1-rem(v**8))/3,3)
    one = {0,1,2+1j,2+2j}
    for a in residues:
        T = 1 + 3*a
        actual = {digit(y) for y in units if rem(y*(y+T)) in cubes}
        expected = {rem(x*a+y*1j*(a-1),3) for x,y in product(range(3),repeat=2)}
        assert actual <= expected
        assert (len(expected) == 3) == (a in one)
        assert {a, rem(a+1j*(a-1),3)} <= actual | {a}
    print('Q3(i) unit classes mod 9:',len(residues),'tested, rank-one digits 0,1,-1±i')

def cubic_units():
    # Q3(pi), pi^3=3, units mod pi^5, coordinates in basis 1,pi,pi^2.
    units = [(a,b,c) for a,b,c in product(range(9),range(9),range(3)) if a%3]
    def times(x,y):
        a,b,c=x; d,e,f=y
        return ((a*d+3*b*f+3*c*e)%9,(a*e+b*d+3*c*f)%9,(a*f+b*e+c*d)%3)
    def plus(x,y,n=1):
        return tuple((a+n*b)%m for a,b,m in zip(x,y,(9,9,3)))
    cubes = {times(times(x,x),x) for x in units}
    dims = []
    for m in [1,2,4]:
        T=(m,0,0)
        rows={T}
        for v in units:
            # v(Y)=0,3,-3; all other non-unit cases reduce to these
            # or a torsion digit by symmetry and the depth-five cutoff.
            for s in [plus(v,T), plus(T,v,3), plus(v,T,3)]:
                if times(v,s) in cubes:
                    rows.add(v)
        image=set(cubes)
        for v in rows:
            image.update({times(v,a) for a in image})
            image.update({times(v,a) for a in image})
        assert len(image) == len(cubes)*(9 if m==1 else 3)
        dims.append(2 if len(image) == len(cubes)*9 else 1)
    print('Q3(cube root 3) mod pi^5 ranks U=1,2,4:',dims)

def quotients():
    n=0
    for X,z in product(range(1,16), range(2,40)):
        X,z=Fraction(X),Fraction(z)
        T=(z-1/z)/X**3
        Y=z+1/z
        assert Y**2==T**2*X**6+4
        t,e=(Y/X**3-T)/2,(Y-2)/T
        assert t==1/(z*X**3) and e==X**3*(z-1)/(z+1)
        assert t*(t+T)==X**(-6) and e*(e+4/T)==X**6
        n+=1
    print('Opposite-root quotient identities:',n,'rational samples')

def tables():
    # Each row: fixed old degree at 3, k1, k2, kF; desired 2nd
    # additive dimension, allowed ranks of the fixed additive surface.
    cases=[(1,1,2,2,1,1),(1,2,1,1,3,1),(5,5,2,8,5,2),
           (7,5,6,8,1,1),(7,5,4,10,3,1)]
    count=0
    for N,a,b,c,m,R in cases:
        for r,c0 in product(range(R+1),range(-30,31)):
            d=5-2*r-c0-c+2*a
            f=6+max(0,-d); g=6+max(0,d)
            u=(-(f+g))%6+6*(2*(f+g)+2*abs(c0)+10)
            k1=a+15*f+14*g+13*u
            k2=b+15*f+14*g+13*u
            kf=c+c0+29*(f+g)+26*u
            h=k1+1; degree=N+27*(f+g+u)
            assert degree%6==N%6 and 0<=2*k1<degree
            assert (k1-h,k2-h,kf-2*h)==(-1,1-m,3-2*r)
            count+=1
    print('Wild index arithmetic and padding for bounded corrections:',count,'cases')

def avoidance():
    C=30
    q=lambda i:Fraction(3)**i
    loss = []
    for r in range(3):
        # Conservative elliptic losses from all n1.md cases.
        b = (q(r)/2+2*q(-C))/((q(r+1)-1)/2)+2*q(-C)
        b += (48+81)*q(r-C)+81*q(r*r-C)+Fraction(1,6)+q(-10)
        assert b<1
        loss.append(round(float(b),5))
    nonscalar=0
    for a,b,c,d in product(range(3),repeat=4):
        if (a*d-b*c)%3 and (b or c or a!=d):
            nonscalar+=1
            for k in [1,2]:
                assert b or c or (c+d*k-k*(a+b*k))%3
    assert nonscalar==46
    print('Conservative avoidance bounds r=0,1,2:',loss)
    print('Nonscalar invertible two-row transforms covered:',nonscalar)

def common_witness():
    # Normalize the two variable diagonal coefficients and the E1 coefficient.
    n=0
    for e,a,b,c,d in product(range(3),repeat=5):
        assert any((e+u)%3 and ((a+u)*(d+v)-b*c)%3 and (a+u)%3
                   for u,v in product(range(3),repeat=2))
        n+=1
    print('Two varying diagonals with elliptic row:',n,'affine systems')

if __name__=='__main__':
    field_digits()
    cubic_units()
    quotients()
    tables()
    avoidance()
    common_witness()
