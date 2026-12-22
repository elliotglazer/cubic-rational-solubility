"""Finite arithmetic checks for tangent-obstruction.md."""
from fractions import Fraction as Q
from itertools import product


def data(a):
    H = a*a + 27
    D = 2*a*H
    h = (a*a-9)/H
    p = (a*a-9)**3/D**2
    return H, D, h, p


def equation(a, point):
    H, D, h, p = data(a)
    X, Y, Z, V = point
    return (D*X**3 + D**2*Y**3 + Z**3 - h*V**3
            + D*((a*a-9)*V-(a*a+3)*Z)*X*Y/4)


def cover(a, x):
    H, D, h, p = data(a)
    A0 = a*x+3
    A1 = (a+3)*x-3*(a-1)
    A2 = (3-a)*x-3*(a+1)
    Ha = a*x*(x*x-9)+27*(x*x-1)
    N = A0*A1*A2/(x*x-1)
    W = A2*(x+1)/(A1*(x-1))
    s = x*(x*x-9)/(x*x-1)
    assert N == a*(9-a*a)*(s+27/a)-216
    assert D**2*a**2*Ha/(2*(x*x-1)) == D**2*(s+27/a)*a**3/2
    S = (3-a)*A1*(x-1)
    R = (a+3)*A2*(x+1)
    assert S-R == 8*a*A0
    return Ha, N, W, A2


def check_orbit(a, x):
    Ha, N, W, A2 = cover(a, x)
    y = (x-3)/(x+1)
    Hb, M, Z, _ = cover(a, y)
    assert Hb/Ha == (y*y-1)/(x*x-1) == -8/(x+1)**3
    assert N == M
    assert Z/W == N*((x-1)/A2)**3


for a, prime, point in [(Q(1,3),61,(0,Q(81,244),11,-16)),
                        (Q(24), 67, (0,Q(-1,2412),1,1)),
                        (Q(9,10), 103, (206,20,-927,-927))]:
    H, D, h, p = data(a)
    assert equation(a, point) == 0
    assert prime % 9 in (4,7) and pow(3, (prime-1)//3, prime) == 1
    assert H.numerator % prime == 0 and H.numerator % prime**2
    alpha = a.numerator*pow(a.denominator, -1, prime) % prime
    W0 = (3-alpha)*pow(3+alpha, -1, prime) % prime
    assert pow(W0,3,prime)==1 and pow(W0,(prime-1)//3,prime)!=1
    cubes = {pow(i,3,prime) for i in range(1,prime)}
    yr = {pow(y,(prime-1)//3,prime) for y in range(2,prime)
          if (y*(y-1))%prime in cubes}
    assert {W0, W0*W0 % prime} <= yr
    Ha, N, W, _ = cover(a, -3/a)
    assert Ha*a*a == 216 and N == 0 and W == (3-a)/(3+a)
    print(a, 'point verified, prime', prime, 'W0 residue', W0,
          'available surface classes', sorted(yr))

count = 0
for i,j in product(range(-12,13), repeat=2):
    a, x = Q(i,7), Q(j,13)
    if not a or (a+3)*x==3*(a-1) or (3-a)*x==3*(a+1):
        continue
    check_orbit(a,x)
    count += 1
print('cover identities:', count, 'rational samples')

a = Q(24)
_, D, _, _ = data(a)
z, X = Q(126), Q(-1,72)
r1, r2 = (a+3)**3 / 27, (3-a)**3 / 27
assert D**2 * X**3 == (z-r1)*(z-r2)/z == -Q(67**2,2)
U0 = -2*(a*a-9)/a**2
W0 = (3-a)/(a+3)
assert z/U0 == (-4)**3
assert (z-r1)/(z-r2) == 1/W0
print("a = 24, mixed pair confirmed", z, 1/W0)
