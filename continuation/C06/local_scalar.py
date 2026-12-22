"""Small ramified local scalar tests for Statements G and H."""
from itertools import product
from functools import lru_cache
from math import ceil
class Ring:
    def __init__(self,e=2):
        self.e=e
        self.pol={2:(3,0),6:(3,9,18,21,15,6)}[e]
        self.m=3*e//2+1
        self.one=(1,)+(0,)*(e-1)
        self.q=(0,1)+(0,)*(e-2)
        self.pow=[self.one]
        for i in range(4*e+3):self.pow.append(self.mul(self.pow[-1],self.q))
        self.cubes=sorted({self.cut(self.cub(x)) for x in self.units(self.m-e)})
        assert len(self.cubes)==2*3**(self.m-2-e)
    def cut(self,x,m=None):
        m=m or self.m
        return tuple(a%3**ceil((m-i)/self.e) for i,a in enumerate(x))
    def rep(self,n):
        return (n,)+(0,)*(self.e-1)
    def mul(self,x,y):
        e=self.e
        w=[0]*(2*e-1)
        for i,a in enumerate(x):
            if a:
                for j,b in enumerate(y):
                    w[i+j]+=a*b
        for i in range(2*e-2,e-1,-1):
            if w[i]:
                for j,b in enumerate(self.pol):w[i-e+j]-=b*w[i]
        return tuple(w[:e])
    def cub(self,x):return self.mul(self.mul(x,x),x)
    def add(self,x,y):return tuple(a+b for a,b in zip(x,y))
    def neg(self,x):return tuple(-a for a in x)
    def valunit(self,x):
        assert any(x)
        n=0
        while x[0]%3==0:
            k=x[0]//3
            x=tuple(a-k*b for a,b in zip(x[1:],self.pol[1:]))+(-k,)
            n+=1
        return n,x
    @lru_cache(None)
    def ukey(self,x):
        return min(self.cut(self.mul(x,y)) for y in self.cubes)
    def key(self,x):
        n,y=self.valunit(x)
        return (n%3,self.ukey(self.cut(y)))
    def units(self,n):
        for a in product((1,2),*[(0,1,2)]*(n-1)):
            yield tuple(sum(r*w for r,w in zip(a,W)) for W in zip(*self.pow[:n]))
    def labels(self,x,more=None):
        # all possible labels T with [x] in W(T)
        v,c=self.valunit(x)
        v%=3
        assert self.key(x)!=self.key(self.one)
        result={self.key(x),self.key(self.mul(x,x))}
        for j in range(1-self.m,self.m):
            if (j-v)%3:continue
            if j:
                for u3 in self.cubes:
                    z=self.mul(c,u3)
                    if j>0:
                        z=self.add(self.one,self.mul(self.pow[j],z))
                    else:
                        z=self.add(self.pow[-j],z)
                        z=self.mul(z,self.pow[v])
                    result.add(self.key(self.mul(x,z)))
            else:
                depth=self.m-1 if more is None else more
                for u in self.units(self.m+depth-self.e):
                    z=self.add(self.one,self.mul(c,self.cub(u)))
                    result.add(self.key(self.mul(x,z)))
        return result
    def classes(self):
        raw={}
        for i in range(3):
            for x in self.units(self.m):
                y=self.mul(self.pow[i],x)
                raw.setdefault(self.key(y),y)
        return raw
def small():
    R=Ring()
    cls=R.classes()
    print(len(cls),'classes and',len(R.cubes),'unit cubes')
    L={R.key(R.one):set(cls)}
    L.update({a:R.labels(t) for a,t in cls.items() if a!=R.key(R.one)})
    print("local plane sizes",set(sum(k in S for S in L.values()) for k in cls))
    assert all(sum(k in S for S in L.values())==9 for k in cls)
    for U in (R.rep(3),R.rep(4),R.add(R.one,R.q)):
        U2=R.mul(U,U)
        out=[]
        for a,t in cls.items():
            p=R.key(R.mul(U,t));q=R.key(R.mul(U2,t))
            for b,c in cls.items():
                if a in L[b] and p in L[b] and q not in L[b]:
                    out.append((a,b))
        print("U",U,"scalar pressure choices",len(out),"examples",out[:4])
def wild():
    R=Ring(6)
    print("wild unit cubes",len(R.cubes))
    for sg in [1,2]:
        beta=R.mul(R.rep(sg),R.pow[4])
        U=R.add(R.one,beta)
        L=R.labels(U,more=4)
        assert all(R.key(R.add(R.one,R.mul(R.rep(t),R.pow[5]))) not in L for t in (1,2))
        assert R.key(R.mul(beta,R.mul(U,U))) not in L
        print("wild pressure tests passed, U =",U,"admissible labels",len(L))
if __name__=="__main__":
    small()
    wild()


def deep_wild():
    R=Ring(6)
    one=R.one
    U=R.rep(4)
    labels8={}
    for d,f in product(range(3),repeat=2):
        T=R.add(R.add(one,R.mul(R.rep(d),R.pow[8])),R.mul(R.rep(f),R.pow[9]))
        labels8[R.key(T)]=T
    assert len(labels8)==9
    for b in (1,2):
        v=R.add(one,R.mul(R.rep(b),R.pow[5]))
        L=R.labels(v,more=5)
        Tset=[T for k,T in labels8.items() if k in L]
        assert len(Tset)==6
        for u in (U,R.mul(U,U)):
            choices=[T for T in Tset if R.key(R.mul(T,u)) in L and
                R.key(R.mul(R.mul(T,u),u)) not in L]
            assert len(choices)==3
            print("deep U test",b,u[0],len(Tset),len(choices))

def residue_pressure():
    # F27 via t^3 = t+1
    field=list(product(range(3),repeat=3))
    def add(x,y):return tuple((a+b)%3 for a,b in zip(x,y))
    def neg(x):return tuple((-a)%3 for a in x)
    def mul(x,y):
        a,b,c=x
        e,f,g=y
        return ((a*e+b*g+c*f)%3,(a*f+b*e+b*g+c*f+c*g)%3,(a*g+b*f+c*e+c*g)%3)
    def poly(x,b):return add(mul(x,x),mul(mul(x,x),mul(x,b)))
    ops=[poly(x,(1,0,0)) for x in field]
    assert len(set(ops))<len(field)
    assert sum(x==y for x,y in product(ops,repeat=2))-len(field)==26
    for v in field[1:]:
        ns=0
        for b in field[1:]:
            S={poly(x,b) for x in field}
            ns+=any(add(x,v) in S and add(x,neg(v)) not in S for x in S)
        assert ns>0
    print("F27 image size",len(set(ops)),"all 26 nonzero residue directions passed")

if __name__=="__main__":
    deep_wild()
    residue_pressure()


def scalar_CM_checks():
    R=Ring(6)
    deep={R.key(R.add(R.one,R.add(R.mul(R.rep(a),R.pow[8]),R.mul(R.rep(b),R.pow[9]))))
          for a,b in product(range(3),repeat=2)}
    q=R.one
    for v in (R.rep(3),R.rep(9)):
        W=R.labels(v,more=4)
        assert len(W & deep)<=3
        print("CM valuation",v[0],"deep labels admitted",len(W & deep))
    b1=R.add(R.one,R.pow[5])
    W=R.labels(b1,more=5)
    assert {R.key(R.rep(i)) for i in [2,4]}<=W and R.key(q) not in W
    t=R.add(q,R.pow[2])
    for U in (R.rep(2),R.rep(4)):
        assert any(R.key(R.add(q,R.mul(t,R.cub(R.mul(R.pow[2],y)))))==R.key(U)
                    for y in R.units(2))
    print("CM unit pressure tests passed")

if __name__=="__main__":
    scalar_CM_checks()
