"""Local Jordan block data for E(M) over F D, F totally ramified, D cubic cyclic."""
from itertools import product
from fractions import Fraction as Q
from functools import lru_cache
from collections import Counter
def inv(a):
    n=len(a)
    m=[list(r)+[Q(i==j) for j in range(n)] for i,r in enumerate(a)]
    for i in range(n):
        u=next(j for j in range(i,n) if m[j][i])
        m[i],m[u]=m[u],m[i]
        d=m[i][i]
        m[i]=[x/d for x in m[i]]
        for j in range(n):
            if j!=i and m[j][i]:
                q=m[j][i]
                m[j]=[x-y*q for x,y in zip(m[j],m[i])]
    return [r[n:] for r in m]
def vec(m,v):
    return tuple(sum(a*b for a,b in zip(r,v)) for r in m)
def ext(d,b,c,a=1):
    # a=1 gives D by r^3+3r^2=3. pi^d=3(1+bpi+cpi^2).
    n=d*3
    def basis(i):
        return tuple(Q(i==j) for j in range(n))
    one,p,r=basis(0),basis(1),basis(d)
    def sub(u,v):return tuple(x-y for x,y in zip(u,v))
    def mul(u,v):
        z=[[Q(0)]*(2*d-1) for j in range(5)]
        for i,x in enumerate(u):
            for j,y in enumerate(v):
                z[i//d+j//d][i%d+j%d]+=x*y
        for j in range(4,2,-1):
            for i,f in enumerate(z[j]):
                z[j-3][i]+=3*a*f;z[j-1][i]-=3*f
        for j in range(3):
            for i in range(2*d-2,d-1,-1):
                f=z[j][i]
                z[j][i-d]+=3*f
                if b:z[j][i-d+1]+=3*b*f
                if c:z[j][i-d+2]+=3*c*f
        return tuple(x for m in z[:3] for x in m[:d])
    def powr(t,j):
        y=one
        for _ in range(j):y=mul(y,t)
        return y
    def div(t,q):
        return vec(inv(list(zip(*[mul(basis(i),q) for i in range(n)]))),t)
    def coord(p,r):
        if d==2:return div(p,r)
        if b:return sub(div(p,r),one)
        return div(mul(r,r),sub(p,r))
    def scale(z,m):return tuple(x*m for x in z)
    th=coord(p,r)
    assert a==1
    r2=scale(sub(sub(scale(one,-3),r),div(scale(one,9),sub(scale(mul(r,r),3),scale(r,-6)))),Q(1,2))
    assert sub(powr(r2,3),scale(sub(one,mul(r2,r2)),3))==scale(one,0)
    sig=coord(p,r2)
    C=inv(list(zip(*[powr(th,i) for i in range(n)])))
    def residue(z,l):
        q=vec(C,z)
        assert all(x.denominator%3 for x in q)
        return [x.numerator*pow(x.denominator,-1,3**l)%3**l for x in q]
    return residue(div(scale(one,3),powr(th,n)),1),residue(div(p,powr(th,3)),2),residue(div(sig,th),2)
def add(x,y):return tuple((a+b)%3 for a,b in zip(x,y))
def neg(x):return tuple(-a%3 for a in x)
def sub(x,y):return add(x,neg(y))
def span(vectors,z):
    S={z}
    for y in vectors:
        if y not in S:S|={add(x,y) for x in S}|{sub(x,y) for x in S}
    return S
def dim(S):return [3**i for i in range(12)].index(len(S))
class Ring:
 def __init__(self,e,carry):
    self.e=e; self.n=n=3*e//2+1
    self.carry=carry
    self.z=(0,)*n;self.o=self.red([1])
    self.ids=[i for i in range(1,n) if i%3]
    self.gener=[self.plus(self.o,self.var(i)) for i in self.ids]
    self.basis=[]
    k=len(self.ids)
    for i in range(1,n):
        if i%3:
            v=tuple(int(j==self.ids.index(i)) for j in range(k))
            self.basis.append((self.gener[self.ids.index(i)],v))
        else:
            self.basis.append((self.cube(self.plus(self.o,self.var(i//3))),(0,)*k))
    if e%2==0:
        # no zeta requires that 3/t^e = +1 mod t
        assert carry[0]==1
    self.corr=[]
    for i,(g,v) in enumerate(self.basis,1):
        assert g[i]!=0 and g[1:i]==self.z[1:i],(i,g)
        t=self.inverse(g)
        self.corr.append((t,self.mul(t,t),g[i],v))
    self.zv=(0,)*(k+1)
    self.cubes={self.cube(self.red([1]+list(t))) for t in product([0,1,2],repeat=(n-1)//3)}
 def red(self,v):
    v=list(v[:self.n])+[0]*max(0,self.n-len(v))
    for i in range(self.n):
        a=(v[i]+1)%3-1
        q=(v[i]-a)//3
        v[i]=a
        if q and i+self.e<self.n:
            for j in range(self.n-self.e-i):v[i+self.e+j]+=q*self.carry[j]
    return tuple(v)
 def plus(self,x,y):return self.red([a+b for a,b in zip(x,y)])
 def minus(self,x,y):return self.red([a-b for a,b in zip(x,y)])
 def var(self,i):return self.red([0]*i+[1])
 def sc(self,x,a):return self.red([z*a for z in x])
 def mul(self,x,y):
    n=self.n
    z=[0]*n
    for i,a in enumerate(x):
        if a:
            for j,b in enumerate(y[:n-i]):z[i+j]+=a*b
    return self.red(z)
 def cube(self,x):return self.mul(x,self.mul(x,x))
 def inverse(self,x):
    t=self.sc(self.o,x[0])
    for i in range(1,self.n):
        v=self.mul(x,t)[i]
        if v:t=self.minus(t,self.sc(self.var(i),v*x[0]))
    return t
 @lru_cache(None)
 def cls(self,x,ord=0):
    if x[0]==-1:x=self.sc(x,-1)
    assert x[0]==1
    v=(0,)*len(self.ids)
    for j,(t,t2,s,w) in enumerate(self.corr,1):
        if x[j]:
            i=x[j]*s
            x=self.mul(x,t if i==1 else t2)
            v=add(v,w) if i==1 else sub(v,w)
    assert x==self.o
    return (ord%3,)+v
 def eval(self,l,x):
    y=self.z
    for c in reversed(l):y=self.plus(self.mul(y,x),self.sc(self.o,c))
    return y
 def scalar(self,d,M):
    n=self.n; out=[self.cls(M,d)]
    prec=len(self.ids)
    for z3 in self.cubes:
        v=self.mul(M,z3)
        if not d:
            # 1−4MZ³ square, also 1+4MZ³ irrelevant since residue not square
            v=self.sc(v,v[0])
            disc=self.minus(self.o,self.sc(v,4))
            u=next((i for i,c in enumerate(disc) if c),n)
            if u==n:
                s=(n+1)//2
                out.append(self.cls(self.red([2])))
                out.extend(self.cls(g) for j,g in zip(self.ids,self.gener) if j>=s)
            elif u%2==0 and disc[u]==1:
                s=u//2
                t=self.var(s)
                for j in range(u+1,n):
                    err=self.minus(self.mul(t,t),disc)[j]
                    if err:t=self.plus(t,self.sc(self.var(j-s),err))
                assert self.mul(t,t)==disc
                out.append(sub(self.cls(self.minus(self.o,t)),self.cls(self.red([2]))))
                out.extend(self.cls(g) for j,g in zip(self.ids,self.gener) if j>=n-s)
        for h in range(d or 3,n,3):
            for sgn in (1,-1):
                v0=self.sc(self.red([0]*h+list(v)),sgn)
                x=v0
                for _ in range(4):
                    r=self.plus(self.minus(self.mul(x,x),x),v0)
                    if r==self.z:break
                    # x->x+r, quadratic correction until order reached
                    f=self.sc(x,2)
                    inv=self.o
                    for _ in range(4):inv=self.mul(inv,self.plus(self.o,f));f=self.mul(f,f)
                    x=self.plus(x,self.mul(r,inv))
                assert self.minus(x,self.mul(x,x))==v0
                out.append(self.cls(self.minus(self.o,x)))
    return span(out,self.zv)
def run(d=3,b=0,c=0,paired=None):
    carry,p,sig=ext(d,b,c)
    print("ring",d,b,c,carry,p,sig,flush=True)
    F=Ring(d,[1,-b,b*b-c])
    L=Ring(3*d,carry)
    p3=L.red(p)
    pi=L.mul(p3,L.var(3))
    sig=L.red(sig)
    sigma=L.mul(sig,L.var(1))
    maps=[L.cls(sig,1)]+[L.cls(L.eval(g,sigma)) for g in L.gener]
    def act(x):
        z=L.zv
        for i,v in zip(x,maps):
            if i:z=add(z,v) if i==1 else sub(z,v)
        return z
    def y(x):return sub(act(x),x)
    def norm(x):return y(y(x))
    assert all(y(norm(x))==L.zv for x in maps)
    gs=[(i,F.red([1]+list(t))) for i in range(3) for t in product([0,1,-1],repeat=F.n-1)]
    lift={F.cls(m,i):(i,m) for i,m in gs}
    def res0(m):
        i,z=lift[m]
        v=L.eval(z,pi)
        for _ in range(i):v=L.mul(v,p3)
        return v
    res={m:L.cls(res0(m)) for m in lift}
    assert len(set(res.values()))==len(res)
    assert all(y(v)==L.zv for v in res.values())
    r={}
    for m,(i,z) in lift.items():
        X=F.scalar(i,z)
        D=L.scalar(0,res0(m))
        assert all(y(v) in D for v in D)
        assert all(res[x] in D for x in X)
        D1={y(v) for v in D};D2={y(v) for v in D1}
        a=dim(X);a3=dim(D2);a2=dim(D1)-2*a3;a1=dim(D)-3*a3-2*a2
        A={x for x in res if res[x] in D1}
        I={x for x in res if res[x] in D}
        assert dim(A)==a2+a3 and dim(I)==a1+a2+a3
        r[m]=(a,a1,a2,a3,a1+a3-a,dim(I)-a,dim(A)-dim(X&A),dim(A&X)-a3)
        if paired:
            paired(F,m,X,A,I,{x for x in res if res[x] in D2},r[m])
        elif a1+a3-a>0 or dim(A&X)>a3:
            print(''.join(map(str,m)),r[m],flush=True)
    print(Counter(r.values()),flush=True)
if __name__=='__main__':run()
