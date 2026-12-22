"""Exact Q(zeta) row reduction in signed6low.solve."""
from fractions import Fraction
import signed6low as lo

class K:
    __slots__=('a','b')
    def __init__(self,a,b=0):
        self.a=Fraction(a);self.b=Fraction(b)
    def __repr__(self):
        if not self.b:return str(self.a)
        return '('+str(self.a)+'+'+str(self.b)+'z)'
    def __eq__(self,z):
        if isinstance(z,K):return self.a==z.a and self.b==z.b
        return not self.b and self.a==z
    def __bool__(self):return bool(self.a or self.b)
    def __add__(self,z):
        if isinstance(z,K):return K(self.a+z.a,self.b+z.b)
        return K(self.a+z,self.b)
    __radd__=__add__
    def __neg__(self):return K(-self.a,-self.b)
    def __sub__(self,z):return self+(-z)
    def __rsub__(self,z):return z+(-self)
    def __mul__(self,z):
        if isinstance(z,K):return K(self.a*z.a-self.b*z.b,self.a*z.b+self.b*z.a-self.b*z.b)
        return K(self.a*z,self.b*z)
    __rmul__=__mul__
    def __pow__(self,n,p=None):
        if n==-1:
            d=self.a**2-self.a*self.b+self.b**2
            return K((self.a-self.b)/d,-self.b/d)
        assert n>=0
        if not n:return K(1)
        a=self**(n//2)
        return a*a*self if n%2 else a*a
    def __mod__(self,p):return self
class ExactField:
    def __rmod__(self,z):return K(z)
def start():lo.setprime(ExactField(),K(0,1))
def check(Klim):
    start()
    for k,i,l,prof,bound in lo.data(Klim):
        if not bound:continue
        m=lo.solve(l,prof)
        print(k,i,prof,len(m),bound)
        assert len(m)==bound
        if i in (446,449,460):
            for a,b in m:print('mark',a.get(0,{}),b.get(0,{}))
        if i in (463,464):
            for a in m:print('mark',a,'norm',lo.norm(l,prof,a,a))
if __name__=='__main__':check(5)
