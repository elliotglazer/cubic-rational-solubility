"""Exact residue certificate for [AB/c] at all simple triangle parameters.
The coefficient k stores the monomial s^j x^i at k=SHIFT*i+j.
"""
from collections import defaultdict
from ast import literal_eval
from pathlib import Path
SHIFT=10000
class P(dict):
    def __init__(self,d):
        if isinstance(d,int): d={0:d}
        super().__init__((k,c) for k,c in d.items() if c)
    def __add__(self,b):
        out=defaultdict(int,self)
        for k,v in P(b).items():out[k]+=v
        return P(out)
    __radd__=__add__
    def __neg__(self):
        return P({k:-v for k,v in self.items()})
    def __sub__(self,b):return self+(-b)
    def __rsub__(self,b):return -self+b
    def __mul__(self,b):
        out=defaultdict(int)
        for i,x in self.items():
            for j,y in P(b).items():out[i+j]+=x*y
        return P(out)
    __rmul__=__mul__
    def __pow__(self,n):
        v=P(1)
        for i in range(n):v*=self
        return v
    def degree(self):
        return max((i//SHIFT for i in self),default=-1)
    def sdegree(self):
        return max((i%SHIFT for i in self),default=-1)
    def coeff(self,d):
        return P({i%SHIFT:v for i,v in self.items() if i//SHIFT==d})
    def at(self,u,h,p):
        return sum(c*pow(u,i//SHIFT,p)*pow(h,i%SHIFT,p) for i,c in self.items())%p
s=P({1:1});x=P({SHIFT:1})
F=s**2+2*s+4;G=4*s**2+2*s+1;E=s**2-s+1;J=2*s**2+3*s+2
Z=2*s*(2*s-1)*(2-s)
Dn=9*(s-1)*E*J
a=-(2-s)*G**2
b=(2*s-1)*F**2
assert a+b==Dn
P1=(s-1)*x**3+Z*(2-s)*F
P2=(2*s-1)*G*x**3-(s-1)*Z**2
R=-(s+1)**2*J*(2*s-1)**2*(2-s)**2*P1*P2
T1=(s-1)*Z+(2*s-1)*F*x
T2=(s-1)*x-(2-s)*G
# D_1*x^3/r_*^3 has denominator Ds.
Ds=72*81*s**3*(s+1)*E*2*Dn*Z**3
Dnum=(72*81*s**3*(s+1)*E*2*(a*T1**3*x**3-b*T2**3*Z**3)+
      72*81*s**2*(s+1)*E*3*J**2*(-a*T1*x**3*Z**2+b*T2*x**2*Z**3)-
      81*(81*s**3+8*(s+1)**2*E**2)*J**3*2*Dn*Z**3*x**3)
# Gamma*x^2/r_* has denominator Js.
Js=9*E*J*Z*2*s*(s-1)
Jnum=2*s*(s-1)*(G*x**3*T1-F*Z**2*T2)+Z*J**2*(F*Z*x-G*x**3)
# A_1*B_1*x^3
ABnum=-F*G*P1*P2
ABs=Dn**2*Z
H=ABnum*Dnum*Js**3 + Jnum**3*ABs*Ds
assert H.degree()==12
coeffs=[literal_eval(i) for i in Path(__file__).with_name('root_short.txt').read_text().splitlines()[1:]]
def pack(cs):
    return P({SHIFT*i+j:c for i,row in enumerate(cs) for j,c in enumerate(row)})
N0=pack(coeffs[:7])
N1=pack(coeffs[7:])
Q=N0**3+R*N1**3
def test():
    from moving_checks import data,polys,trim,gcd
    p=1009
    inv=lambda n:pow(n,-1,p)
    ok=0
    for h in range(2,40):
        if F.at(0,h,p)==0:continue
        H0=(2*h-1)*(2-h)*inv(8*h)%p
        alpha=-(2-h)*(h+1)*G.at(0,h,p)*inv(2*h*F.at(0,h,p))%p
        f=data(p,H0,True,alpha)
        if not f:continue
        scale=G.at(0,h,p)*inv(9*E.at(0,h,p)*J.at(0,h,p))%p
        r=4*h*h*F.at(0,h,p)*G.at(0,h,p)*inv(9*(h+1)*E.at(0,h,p)*J.at(0,h,p)**3)%p
        for u in (1,2,3):
            A0,B0,D0,J0,Bad=f(u*scale)
            assert Dnum.at(u,h,p)*inv(Ds.at(u,h,p))%p==D0*inv(r**3*scale**3)%p
            assert Jnum.at(u,h,p)*inv(Js.at(u,h,p))%p==J0*inv(r**1*scale**2)%p
            assert ABnum.at(u,h,p)*inv(ABs.at(u,h,p))%p==A0*B0*inv(scale**3)%p
        pp=lambda a:trim([a.coeff(i).at(0,h,p) for i in range(a.degree()+1)])
        if len(pp(H))==13 and len(gcd(pp(H),pp(N1),p))==1:ok+=1
    assert ok
    print('Finite nonzero resultant witnesses and normalization tests',ok)
test()
print('x,s-degrees H,Q',H.degree(),H.sdegree(),Q.degree(),Q.sdegree())
assert Q.sdegree()+(Q.degree()-H.degree()+1)*H.sdegree()<SHIFT
while Q.degree()>=12:
    n=Q.degree()
    Q=H.coeff(12)*Q-Q.coeff(n)*x**(n-12)*H
    assert Q.degree()<n
print('Exact remainder',len(Q),'nonzero terms')
assert not Q
