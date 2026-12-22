"""Check both local parameter maps and their algebraic identities."""
from fractions import Fraction as F
from itertools import product


def p1(b, c):
    return -5*c*c+9*b*b+4*b*c*c-4*b**3-1


def p2(b, c):
    return F(27,2)*c-27*b*c+4*c**3


def norm(a, b, c, d):
    return (a * ((a+c)**2-b*(b-d*c))
            + d*c * (b*(a+c)-c*(b-d*c))
            - d*b * (b*b-c*(a+c)))


n = 0
for b,c in product(range(-12,13),repeat=2):
    if p1(b,c)*p2(b,c):
        d = -p1(b,c)/p2(b,c)
        a = F(-9,4)*d
        assert 4*norm(a,b,c,d) == d*(1-(3*a+2*c)**2)
        n += 1
    if (b*b-1)*(c**3-9*c+4*b**3):
        d=F(4*(1-b*b), c**3-9*c+4*b**3)
        assert 4*norm(1,b,0,d)==d*(c**3-9*c)
        n += 1
print("norm identities",n)

# Test every residue target at every prime from 5 through 103.
n = 0
for q in range(5,104):
    if any(q%p==0 for p in range(2,q)):
        continue
    attained=[set(),set()]
    for b,c in product(range(q),repeat=2):
        pairs = [
            (4*(1-b*b), c**3-9*c+4*b**3, -8*b, 0, 12*b*b, 3*c*c-9),
            (-2*p1(b,c), int(2*p2(b,c)), -2*(18*b+4*c*c-12*b*b),
             -2*(-10*c+8*b*c), -54*c, 27-54*b+24*c*c)]
        for j,(P,Q,Pb,Pc,Qb,Qc) in enumerate(pairs):
            if Q%q:
                d=P*pow(Q,-1,q)%q
                if (Pb-d*Qb)%q or (Pc-d*Qc)%q:
                    attained[j].add(d)
            elif P%q==0:
                attained[j].update(d for d in range(q) if (Pb-d*Qb)%q or (Pc-d*Qc)%q)
    assert all(len(a)==q for a in attained), (q,[set(range(q))-a for a in attained])
    n+=2*q
print("all smooth reduced targets at primes 5 to 103",n)

n=0
for e in range(1, 244):
    if e%3==0:
        continue
    for z in (1,2):
        if (1+e*z**3)%3:
            continue
        residues=[]
        for y in range(9):
            b,c=-1+3*y,3*z
            h=(p1(b,c)+F(e,9)*p2(b,c))/9
            assert h.denominator in (1,2)
            residues.append(h.numerator * pow(h.denominator,-1,9) % 9)
        assert len(set(residues))==9
        assert all((u-v+4)%3==0 for u,v in zip(residues[1:],residues))
        n+=1
print("3-adic order -2 normalized maps modulo nine", n)
