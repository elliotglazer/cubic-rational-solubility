"""Exact algebra and F3 leading-term checks for result.md. No dependencies."""
from itertools import product
from collections import defaultdict
from fractions import Fraction as Q

# Sparse Laurent polynomials in A,B,x0,yc,lambda modulo lambda^2+3
# and yc^2 = x0^3+(A*x0+B)^2/4.
class P(dict):
    def __add__(p,q):
        q=as_poly(q)
        return P((m,p.get(m,0)+q.get(m,0)) for m in set(p)|set(q) if p.get(m,0)+q.get(m,0))
    __radd__=__add__
    def __neg__(p): return P((m,-a) for m,a in p.items())
    def __sub__(p,q): return p+(-q)
    def __rsub__(p,q): return -p+q
    def __mul__(p,q):
        out=defaultdict(Q)
        for m,a in p.items():
            for n,b in as_poly(q).items():
                i,j,k,h,l=(x+y for x,y in zip(m,n))
                v=a*b*(-3)**(l//2)
                l=l%2
                if h==2:
                    out[i,j,k+3,0,l]+=v
                    out[i+2,j,k+2,0,l]+=v/4
                    out[i+1,j+1,k+1,0,l]+=v/2
                    out[i,j+2,k,0,l]+=v/4
                else:
                    out[i,j,k,h,l]+=v
        return P((m,a) for m,a in out.items() if a)
    __rmul__=__mul__
    def __truediv__(p,q): return p*Q(1,q)
    def __pow__(p,n):
        assert n>=0
        return as_poly(1) if n==0 else p*(p**(n-1))

def as_poly(s): return s if isinstance(s,P) else P({(0,)*5:Q(s)}) if s else P()
A,B,X,Y,L=(P({tuple(int(i==j) for i in range(5)):Q(1)}) for j in range(5))
U=P({(0,0,-1,0,0):Q(1)})
x=X+A*B*U+B**2*U**2
y=Y*(1-A*B*U**2-2*B**2*U**3)
assert y**2==x**3+A**2*x**2/4-9*A*B*x/2-B*(A**3+27*B/4)
f=y+L*(A*x/2+A**3/9+3*B/2)
assert f==(Y*U+L*(A/6+B*U/2))**3
assert f*(2*y-f)==(x+A**2/3)**3
assert (A*L/(-3))**3==L*A**3/9
X0=(x+A**2/3)/3
assert y**2==27*(X0**3-(A*X0-(A**3-27*B)/27)**2/4)
print('Rational identities OK: Vélu, pullback, norm, scalar, shifted equation')
# Compare T^0,T^2 coefficients with G=epsilon*T*gamma/e, K=T*k0/e.
# Both are now uniquely determined by F3 equations even when originally
# in F3(T), since Frobenius has no kernel.
out=[]
for c,j,eps,G,K in product([1,-1],[0,1],[1,-1],range(3),range(3)):
    if j==0 and K: continue
    if (c+j+2*c*G**3)%3 or (K**3-2*G**3)%3: continue
    out.append((c,j,eps,G,K))
assert out==[(1,1,1,2,1),(1,1,-1,2,1),(-1,1,1,0,0),(-1,1,-1,0,0)]
print('F3 solutions (c,j,epsilon,G,K):',out)
# Check valuation possibilities in sixths of v(3), before v(H)=2/3.
assert [m for m in range(1,4) if 3*m%2==0]==[2]
print('Small possible value of v(H) is 1/3')
# Two related checks on the signed limit and the splitting formula.
# Substitute A=6, B=9 in the equality for Y0, after eliminating lambda^2.
# Real part: -(A*x/2 + A^3/9+3B/2)/3 = -(1+6*(x+A^2/3)/3)/2.
A0,B0=Q(6),Q(9)
assert -(A0*x/2+A0**3/9+3*B0/2)/3==-(1+6*(x+A0**2/3)/3)/2
t=X
xn=t**2-A**2/4
assert t*xn+L*(A*xn/2+A**3/9)==(t+L*A/6)**3
print('Limit and nodal splitting identities OK')
a,b=1,42
assert a**3-27*b==-11*103
assert pow(3,34,103)==1 and pow(7,34,103)==56
assert 1568**2+a*140*1568+b*1568==140**3
counts=[]
for p in (5,13):
    assert b*(a**3-27*b)%p
    counts.append(1+sum((j*j+a*i*j+b*j-i**3)%p==0 for i in range(p) for j in range(p)))
assert counts==[3,12]
print('Marked source (1,42): good point counts',counts,'; cubic residues mod 103:',[pow(z,34,103) for z in (3,7)])
