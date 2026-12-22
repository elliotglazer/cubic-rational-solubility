"""Finite and exact checks for classification.tex. Standard library only."""
from fractions import Fraction as Q
from itertools import product

def red(a, modulus):
    a=Q(a)
    return a.numerator*pow(a.denominator,-1,modulus)%modulus

def valuation(a):
    a=Q(a)
    assert a
    return valuation_integer(a.numerator)-valuation_integer(a.denominator)

def valuation_integer(a):
    assert a
    n=0
    while a%3==0:
        n+=1
        a//=3
    return n

# Q(sqrt(-3)) with the generator lambda written as j below.
class E:
    def __init__(self,x=0,y=0):
        if isinstance(x,E): self.x,self.y=x.x,x.y
        else: self.x,self.y=Q(x),Q(y)
    def __add__(self,z):
        z=E(z)
        return E(self.x+z.x,self.y+z.y)
    __radd__=__add__
    def __neg__(self): return E(-self.x,-self.y)
    def __sub__(self,z): return self+(-E(z))
    def __rsub__(self,z): return (-self)+z
    def __mul__(self,z):
        z=E(z)
        return E(self.x*z.x-3*self.y*z.y,self.x*z.y+self.y*z.x)
    __rmul__=__mul__
    def inverse(self):
        n=self.x**2+3*self.y**2
        return E(self.x/n,-self.y/n)
    def __truediv__(self,z): return self*E(z).inverse()
    def __rtruediv__(self,z): return self.inverse()*z
    def __eq__(self,z):
        z=E(z)
        return self.x==z.x and self.y==z.y
    def __repr__(self):return "E(%s,%s)"%(self.x,self.y)
j=E(0,1)

# Check the symbolic linear identity at 52 distinct a, using the four
# coordinate vectors to cover all S0,T0,x,y.
cases=0
for n in range(2,15):
    m=(n+2)//3
    for u in (1,2,4,7):
        a=Q(u,3**n)
        b=1/(27*a)
        d=-a-b
        delta=3*j*(a-b)
        assert delta*delta==4-27*d*d
        e=9*d/(delta+2)
        ell=1/(3*j*a)
        assert e==j*(1-ell)/(1+ell)
        for i in range(4):
            S0,T0,x,y=[int(i==k) for k in range(4)]
            S,T=3**(m-1)*S0,3**(m-1)*T0
            tr1=3**m*x+3*a*3**(2*m)*y
            tr2=2*T+3*a*3**m*x+Q(3**(2*m)*y,3)
            F=e*S+((delta+4)*3*T-2*e*tr1-6*tr2)/(3*delta)
            R=(T0-S0/(3*a)-2*3**m*y)+j*(S0+2*x-T0/(9*a))
            assert F*(1+ell)==3**(m-1)*R
            cases+=1
print("exact change of variables in Q(sqrt(-3))",cases)

def find_hensel_solution(n,A):
    # The auxiliary units A are tested exhaustively modulo 243.
    m=(n+2)//3
    a=Q(A,3**n)
    alpha=3**(3*m)*a
    d=-a-1/(27*a)
    rho=d/(4*a)
    assert valuation(d)==-n and valuation(rho)==0
    ell=red(-1/(9*a),9)
    def eq(S,T,x,y):
        return Q(3**(3*m-3),1)/alpha*T**3+x**3+alpha*y**3-3**m*T*x*y-rho*S*(S*S-T*T)
    def check_R(S,T,x,y):
        r=T-S/(3*a)-2*3**m*y
        s=S+2*x-T/(9*a)
        if n==2: return red(-r/(3*s),9)==ell
        return red(s/r,9) in [0,ell,-ell%9]
    if n==2:
        xs=[]
        for z in range(3):
            # Cubing identifies units mod 9 with the cube units mod 27.
            matches=[x for x in range(9) if red(eq(1,0,x,3*z),27)==0]
            assert len(matches)==1 and matches[0]%3==2
            xs.extend(matches)
        assert len(set(xs))==1
        assert sum(check_R(1,0,xs[z],3*z) for z in range(3))==1
    if n==3:
        x=red(-1/alpha,3)
        S=next(s for s in range(9) if (s+2*x)%3==0 and red(eq(s,1,x,0),9)==0)
        assert S%3 and check_R(S,1,x,0)
    if n==4:
        found=0
        for X in range(3):
            S=next(s for s in range(0,9,3) if red(eq(s,1,3*X,0),9)==0)
            assert S==red(Q(3,A),9) and S
            found+=check_R(S,1,3*X,0)
        assert found==1

n3=0
for n in (2,3,4):
    for A in range(1,243):
        if A%3:
            find_hensel_solution(n,A)
            n3+=1
print("3-adic residue cases n=2,3,4",n3)

# Multiplication matrix in 1,pi,pi^2 with pi^3=b(pi^2-1).
def det(M):
    return sum(M[0][i]*(M[1][(i+1)%3]*M[2][(i+2)%3]-
                        M[1][(i+2)%3]*M[2][(i+1)%3]) for i in range(3))
nn=0
for b,a,c,e in product((3,6),range(9),range(9),range(9)):
    if not a%3:continue
    M=[[a,-b*e,-b*c-b*b*e],[c,a,-b*e],[e,c+b*e,a+b*c+b*b*e]]
    assert det(M)%9==a**3%9
    nn+=1
print("norm units of order -1 case, modulo nine",nn)
