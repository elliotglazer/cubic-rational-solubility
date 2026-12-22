from fractions import Fraction as F
def pol(*c):return trim([F(a) for a in c])
def trim(p):
    while p and not p[-1]:p.pop()
    return p
def add(a,b):return trim([(a[i] if i<len(a) else 0)+(b[i] if i<len(b) else 0) for i in range(max(len(a),len(b)))])
def neg(a):return [-x for x in a]
def mul(a,b):
    c=[F(0)]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b):c[i+j]+=x*y
    return trim(c)
def quo(a,b):
    c=[F(0)]*(len(a)-len(b)+1)
    if not b:raise ZeroDivisionError
    while len(a)>=len(b):
        i=len(a)-len(b);c[i]=a[-1]/b[-1]
        a=add(a,[0]*i+[-c[i]*x for x in b])
    return trim(c),a
def gcd(a,b):
    while b:a,b=b,quo(a,b)[1]
    return [x/a[-1] for x in a]
class Rf:
    def __init__(self,n,d=None):
        if isinstance(n,Rf):self.n=n.n;self.d=n.d;return
        if not isinstance(n,list):n=pol(n)
        if d is None:d=pol(1)
        if not d:raise ZeroDivisionError
        g=gcd(n,d)
        nn,dd=quo(n,g)[0],quo(d,g)[0]
        self.n=[x/dd[-1] for x in nn];self.d=[x/dd[-1] for x in dd]
    def __add__(self,t):
        t=Rf(t);return Rf(add(mul(self.n,t.d),mul(t.n,self.d)),mul(self.d,t.d))
    __radd__=__add__
    def __neg__(self):return Rf(neg(self.n),self.d)
    def __sub__(self,t):return self+-Rf(t)
    def __rsub__(self,t):return -self+t
    def __mul__(self,t):
        t=Rf(t);return Rf(mul(self.n,t.n),mul(self.d,t.d))
    __rmul__=__mul__
    def inv(self):return Rf(self.d,self.n)
    def __truediv__(self,t):return self*Rf(t).inv()
    def __rtruediv__(self,t):return self.inv()*t
    def __pow__(self,n):
        if n<0:return self.inv()**-n
        r=Rf(1)
        for i in range(n):r*=self
        return r
    def __repr__(self):
        return ' '.join(map(str,self.n))+' / '+' '.join(map(str,self.d))
    def factor(self):
        out=[]
        for pp in (self.n,self.d):
            if not pp:return '0'
            f=[]
            for name,b in factors:
                cnt=0
                while True:
                    q,r=quo(pp,b.n)
                    if r:break
                    pp=q;cnt+=1
                if cnt:f.append(f'{name}^{cnt}')
            f+=['['+' '.join(map(str,pp))+']']
            out.append(' '.join(f))
        return ' / '.join(out)
t=Rf(pol(0,1))
w=t*(t+1);H=t**3;Q=(t+1)**3
D=3*w+2;J=D/Q;R=H*J;A=J+2-1/H;B=J+H
L=(w-1)*(2*w+1)**2/(H*(Q+1)**2)
C=(A-L*B)/(1-L)
V=(A*A-4*R-L*(B*B-4*R))/(R*(1-L))
factors=[('t',t),('t1',t-1),('tp',t+1),('t2',t+2),('w',w-1),('wp',w+1),('w2',2*w+1),('w3',3*w+1),('D',D),('φ',t*t-t+1),('φ2',t*t+2*t+2)]
if __name__=='__main__':
 for x in ('L','1-L','A','B','R','A-B','C','V','C*C-4*R','V-(C*C-4*R)/R','A*A-4*R','B*B-4*R'):
    print(x,eval(x).factor())
