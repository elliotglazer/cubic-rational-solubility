"""C06 local paired scalar checks. θ^(2m)=-3."""
from itertools import product
from collections import Counter
from functools import lru_cache
F=range(3)
def add(x,y):return tuple((a+b)%3 for a,b in zip(x,y))
def neg(x):return tuple(-a%3 for a in x)
def sub(x,y):return add(x,neg(y))
def span(items,zero):
    v={zero}
    for y in items:
        if y not in v:v=v|{add(x,y) for x in v}|{sub(x,y) for x in v}
    return v
def dim(L):return [3**i for i in range(10)].index(len(L))
class K:
    def __init__(self,m):
        self.m=m; self.e=2*m; self.n=3*m+1
        self.one=self.red([1])
        ids=[i for i in range(1,self.n) if i%3 or i==self.n-1]
        self.gens=[self.plus(self.one,self.red([0]*i+[1])) for i in ids]
        self.z=(0,)*(self.e+2)
        cubes={self.pow(self.red([l,*a]),3) for l in (1,-1) for a in product(F,repeat=m)}
        self.cubes=cubes
        codes={}; elems={}
        for a in product(F,repeat=len(ids)):
            u=self.one
            for x,j in zip(self.gens,a):
                if j:u=self.mul(u,self.pow(x,j))
            elems[a]=u
            for c in cubes:
                z=self.mul(u,c)
                assert z not in codes
                codes[z]=(0,)+a
        assert len(codes)==2*3**(self.n-1)
        self.codes=codes; self.elems=elems
        self.conj=[(1,)+self.z[1:]]+[codes[self.bar(u)] for u in self.gens]
        vecs=[(0,)+x for x in elems]
        self.fixed={(i,)+x[1:] for x in vecs if self.barvec(x)==x for i in F}
        self.anti={x for x in vecs if self.barvec(x)==neg(x)}
        assert len(self.fixed)==len(self.anti)==3**(m+1)
        unitpairs={}
        for h in codes:
            if h[0]!=1:continue
            t=add(codes[h],codes[self.plus(h,self.one)])
            unitpairs.setdefault(t,set()).add(codes[h])
        self.unitpairs=unitpairs
        j=self.red([0]*m+[1 if m==1 else -1])
        self.zeta=sub(codes[self.plus(j,self.red([-1]))],codes[self.red([2])])
        self.beta=sub(codes[self.plus(self.one,self.scale(j,3))],codes[self.plus(self.one,self.scale(j,-3))])
        self.U=(m%3,)+self.z[1:]
        self.four=codes[self.red([4])]
        self.us=[self.U,add(self.U,self.four),sub(self.U,self.four)]
        self.ws=[add(self.zeta,z) for z in [self.z,self.beta,neg(self.beta)]]
        self.Xe=self.X(self.z)
        self.P=self.fixed if m==1 else self.Xe
    def red(self,x):
        n,e=self.n,self.e
        z=list(x)+[0]*max(0,n-len(x))
        for k in range(n):
            a=(z[k]+1)%3-1
            if k+e<n:z[k+e]-=(z[k]-a)//3
            z[k]=a
        return tuple(z[:n])
    def scale(self,x,t):return self.red([a*t for a in x])
    def plus(self,x,y):return self.red([a+b for a,b in zip(x,y)])
    def mul(self,x,y):
        z=[0]*self.n
        for i,a in enumerate(x):
            if a:
                for j,b in enumerate(y[:self.n-i]):z[i+j]+=a*b
        return self.red(z)
    def pow(self,x,n):
        y=self.one
        for _ in range(n):y=self.mul(x,y)
        return y
    def bar(self,x):return self.red([a*(-1)**i for i,a in enumerate(x)])
    def barvec(self,x):
        z=self.z
        for a,t in zip(x,self.conj):
            if a:z=add(z,t if a==1 else neg(t))
        return z
    def norm(self,x):return add(x,self.barvec(x))

    @lru_cache(None)
    def W(self,t):
        p=span([t]+list(self.unitpairs.get(t,set())),self.z)
        for i in range(3 if t[0]==0 else t[0],self.n,3):
            if len(p)==3**(self.m+1):break
            for c in self.cubes:
                T=self.mul(c,self.elems[t[1:]])
                T=self.red([0]*i+list(T))
                x=T
                for _ in range(self.n//i):
                    x=self.plus(T,self.scale(self.mul(x,x),-1))
                assert self.plus(x,self.mul(x,x))==T
                h=self.codes[self.plus(x,self.one)]
                if h not in p:p=span(list(p)+[h],self.z)
        assert len(p)==3**(self.m+1),(self.m,t,len(p))
        return p
    def X(self,t):return self.W(t)&self.fixed
    def code(self,M,u,w):
        T=sub(M,u); M0=add(M,self.U)
        A=self.X(M0); Z=self.X(T)
        W=self.W(add(M,w))
        norm={self.norm(x) for x in W}
        q=span(A|norm,self.z)
        return (dim(A),dim(Z),dim(norm),dim(q),dim(span(q|self.P,self.z)),dim(W&self.anti),dim(W&self.fixed))
    def summary(self):
        print("m",self.m,"ω",self.ws,"u",self.us,"Xe",self.Xe,flush=True)
        for i,u in enumerate(self.us):
            for j,w in enumerate(self.ws):
                counts=Counter(self.code(M,u,w) for M in self.fixed)
                ok=Counter({k:v for k,v in counts.items() if k[3]==k[4]})
                print(i,j,'ok',sum(ok.values()),sorted(ok.items()),flush=True)
if __name__=='__main__':
    for m in (1,3):K(m).summary()
