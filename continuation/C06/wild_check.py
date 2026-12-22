"""F_81 checks for C06 X. Independent finite-field arithmetic."""
from itertools import product

class F(tuple):
    def __new__(cls,x):
        if type(x)==F:return x
        if isinstance(x,int):x=(x,0,0,0)
        return tuple.__new__(cls,[v%3 for v in x])
    def __add__(x,y):return F([u+v for u,v in zip(x,F(y))])
    __radd__=__add__
    def __neg__(x):return F([-v for v in x])
    def __sub__(x,y):return x+(-F(y))
    def __rsub__(x,y):return F(y)+(-x)
    def __mul__(x,y):
        y=F(y);w=[0]*7
        for i,a in enumerate(x):
            for j,b in enumerate(y):w[i+j]+=a*b
        for j in (6,5,4):
            w[j-4]-=2*w[j];w[j-3]-=w[j]
        return F(w[:4])
    __rmul__=__mul__
    def __pow__(x,k):
        if k<0:
            assert x!=F(0)
            k%=80
        z=F(1);a=x
        while k:
            if k%2:z=z*a
            a=a*a;k//=2
        return z
    def trace(x):return x+x**3+x**9+x**27
def data():
    field=[F(t) for t in product(range(3),repeat=4)]
    assert all(x**80==F(1) for x in field[1:])
    Kset=[x for x in field if x.trace()==F(0) and x**40==F(-1)]
    print("nonsquare trace-zero choices",len(Kset))
    for v,a,r in ((((0,2,1,0)),(1,1,2,2),0),((0,1,0,0),(1,0,2,1),1)):
        v,a=F(v),F(a)
        assert v**3 in Kset and a*a==1+v**-2 and (a*v**-3).trace()==F(r)
    for K in Kset:
        V=K**27
        assert V**3==K
        assert K**2 not in {F(i) for i in range(3)}
        for s in (1,-1):
            assert len({x+s*K*x**3 for x in field})==81
        # Grade-one mixed classes span K times trace-zero residues.
        image={K*(x**3-x) for x in field}
        assert len(image)==27
        annihilator={y for y in field if all((x*y).trace()==F(0) for x in image)}
        assert annihilator=={j*K**-1 for j in range(3)}
        assert K not in annihilator
        y1=[x for x in field[1:] if x**2==1+V**-2]
        print("K",K,"V",V,"T intersections",[(tuple(x), (x*K**-1).trace()[0]) for x in y1])
if __name__=='__main__':data()
