"""Rational arithmetic checks of the Hesse equations, independent of a CAS."""
from fractions import Fraction as R
from itertools import product


def discriminant(A, B, C, D):
    return B**2*C**2 - 4*A*C**3 - 4*B**3*D - 27*A**2*D**2 + 18*A*B*C*D


def cardano(A, B, C, D, value):
    q = 2*B**3 - 9*A*B*C + 27*A**2*D
    delta = discriminant(A, B, C, D)
    assert (2*value-q)**2 == -27*A**2*delta


def coefficients(M):
    d = 2*(M+18)
    return -M*(M+2)/d, -M*(M-6)/d, 12*M/d, -36/d


def check_character_pencil():
    for i in range(2, 90):
        m = R(i)
        M = -9*(3*m*m+1)/2
        A, B, C, D = coefficients(M)
        h = M/(M+18)
        delta = discriminant(A, B, C, D+1)
        assert delta == M**4*(2*M+9)/(4*(M+18)**2)
        assert B**2-3*A*C == M*(M+6)*h/4
        star = D+1 + delta/(27*A**2)
        assert discriminant(A, B, C, star)/delta == 16/(27*m**2+5)**2
        n = 27*(3*m+1)**3*(3*m*m+1)**3/64
        cardano(A, B, C, D+1, n/((m-1)**2*(m+1)))
        cardano(A, B, C, star, -n/((m-1)*(m+1)**2))
    print("Discriminants, nonzero depressed coefficient and two Cardano classes checked.")


def check_third_axis():
    for i, j in product(range(1, 22), range(14)):
        M, z = R(i), R(j)
        A, B, C, D = coefficients(M)
        h = M/(M+18)
        U, V = (M*z-6)/6, ((M+6)*z-6)/6
        G = A*z**3 + B*z**2 + C*z + D
        assert G == U**3-h*V**3
        H = G+1
        Gp = 3*A*z**2+2*B*z+C
        P = -(M+18)*z*(z+1)
        Q = (M-6)*z*(z+1)-6
        R0 = 3*(M+2)*z**3 + 4*M*z**2 + (M-18)*z-6
        assert R0 == -P-6*H/h
        assert G*P**3+H*Q**3/h == R0**3
        derivative = Gp*P*Q + 3*G*H*6*(M+18)*(2*z+1)
        assert derivative == R0**2*h*(M*z-9)
    print("Degree-nine elliptic identity and exact holomorphic differential checked.")


def check_examples():
    for a, z in [(R(9), R(6)), (R(-9), R(-6)), (R(-9,37), R(-42,37))]:
        D = 2*a*(a**2+27)
        h = (a**2-9)/(a**2+27)
        assert D == 9*z**3
        assert -D + (2*a)**3 - h*(3*z)**3 == 0
    print("Three elementary rational points checked.")


def check_seven():
    # Orientation at both primes of the quadratic cyclotomic field.
    p = 7
    order = 1 + sum((y*y - x**3 - 2) % p == 0
                    for x, y in product(range(p), repeat=2))
    assert order == 9
    trace = p + 1 - order
    assert trace == -1 and trace**2 - 4*p == -27
    for zeta in (2, 4):
        derivative = (zeta**2-zeta) % p
        signed = [i for i in (-1, 1) if (trace + 3*i*derivative) % p == 0]
        kappa3 = [i for i in (-1, 1) if pow(zeta, i % 3, p) == pow(3, 2, p)]
        # pi=(-1+3*i*lambda)/2, so (bar(pi)-pi)/lambda^3=i.
        assert signed == [-kappa3[0]] and len(kappa3) == 1
    for z in range(2, 30):
        for x in (R(1), R(3, 7)):
            X, Y = (z-1)/x, R(-z)
            assert X**3-Y*(Y+1) == (z-1)/x**3*((z-1)**2-z*x**3)
    print("Compact-type outer model, trace at seven and both CM orientations checked.")


if __name__ == "__main__":
    check_character_pencil()
    check_third_axis()
    check_examples()
    check_seven()
