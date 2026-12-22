"""C05. Rational quotient identities, Hesse parameters and small residual groups."""
from fractions import Fraction as F
from itertools import product, combinations

def check_quotient(A, B, x0, t, u, a, b, j):
    # X=x+t/(x-x0)+u/(x-x0)^2, Y=y*dX/dx.
    # Clearing (x-x0)^6 gives polynomials of degree at most 9 on both sides.
    for x in range(12):
        h = x-x0
        n = x*h*h + t*h + u
        deriv = h**3-t*h-2*u
        assert (x**3+A*x+B)*deriv**2 == n**3+a*n*h**4+b*h**6
    assert F(1728*4*a**3, 4*a**3+27*b**2) == j
    print("Verified quotient at x =",x0,"target j =",j)

check_quotient(0, 1, -1, 3, 0, -15, 22, 54000)
check_quotient(0, 16, -4, 96, -192, -480, 4048, -12288000)

def hesse(t):
    return 27*t*(t+8)**3/(t-1)**3

for j,t in ((54000,F(2)),(-12288000,F(8,9))):
    assert hesse(t)==j
    coeffs = [27, 27*24-j, 27*192+3*j, 27*512-3*j, j]
    q = [F(coeffs[0])]
    for a in coeffs[1:]:
        q.append(a+t*q[-1])
    assert q.pop()==0 and all(x.denominator==1 for x in q)
    q = list(map(int,q))
    assert q[0]%7 and all(sum(c*k**(3-i) for i,c in enumerate(q))%7 for k in range(7))
    print("j =", j, "unique rational Hesse parameter", t, "remaining cubic",q,"irreducible mod 7")
assert hesse(F(0))==hesse(F(-8))==0
assert 8 not in {x*x%19 for x in range(19)}
assert 3**3-3*3+1 == 19

# Weyl Sylow P=V semidirect C3 as pairs (rotation vector, cyclic exponent).
V = list(product(range(3), repeat=3))
P = list(product(V,range(3)))
one = ((0,0,0),0)
def mult(x,y):
    a,i=x
    b,j=y
    return tuple((a[k]+b[(k-i)%3])%3 for k in range(3)),(i+j)%3
tab={(a,b):mult(a,b) for a in P for b in P}
def gen(S,g):
    if g in S: return S
    out = set(S)
    todo = list(out)
    while todo:
        h = todo.pop()
        for x in (g,*S):
            z=tab[h,x]
            if z not in out:
                out.add(z)
                todo.append(z)
    return frozenset(out)
groups={frozenset([one])}
queue=list(groups)
while queue:
    S=queue.pop()
    for g in P:
        H=gen(S,g)
        if H not in groups:
            queue.append(H)
            groups.add(H)
def kind(S):
    rot=[v for v,i in S if i==0]
    if len(rot)==len(S):
        if len(S)==1: return "1"
        if len(S)==3: return ["","support1","support2","I"][max(sum(x!=0 for x in v) for v in rot)]
        if len(S)==9:
            a=next(v for v in V[1:] if all(sum(x*y for x,y in zip(v,w))%3==0 for w in rot))
            return ["","zero","Rep","A"][sum(x!=0 for x in a)]
        return "V"
    if len(S)==81:return "P"
    k=next(sum(v)%3 for v,i in S if i==1)
    return {3:"support2",9:"C9" if k else "A",27:"B3" if k else "H3"}[len(S)]
counts={}
for S in groups:
    c=kind(S)
    counts[c]=counts.get(c,0)+1
    ab=all(tab[x,y]==tab[y,x] for x,y in combinations(S,2))
    assert ab==(c not in ("H3","B3","P"))
    assert any(tab[tab[x,x],x]!=one for x in S)==(c in ("C9","B3","P"))
print("Sylow subgroup census",len(groups), sorted(counts.items()))
assert len(counts)==12
