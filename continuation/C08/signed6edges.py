"""Exact pencil discriminants and their local Newton polygons."""
from fractions import Fraction
from math import comb
import signed6families as sf
import signed6low as lo
import signed6exact as se
import signed6scan as sc
import signed_pure as sp

q=37
zeta=10
# exact arithmetic in Z[zeta_3]
K=se.K
def add(x,y):return (x[0]+y[0],x[1]+y[1])
def neg(x):return (-x[0],-x[1])
def mul(x,y):
    a=x[0]*y[0];b=x[1]*y[1]
    return (a-b,(x[0]+x[1])*(y[0]+y[1])-a-2*b)
def scale(x,n):return (x[0]*n,x[1]*n)
zero=(0,0)
def det(M):
    partial={0:(1,0)}
    for row in M:
        new={}
        for mask,x in partial.items():
            for j,y in enumerate(row):
                if mask>>j&1:continue
                m=mask+(1<<j)
                a=mul(x,y)
                if bin(mask>>j).count('1')%2:a=neg(a)
                new[m]=add(new.get(m,zero),a)
        partial=new
    return partial[(1<<len(M))-1]
def bez(F):
    a=[scale(F[i],i) for i in range(1,7)]
    b=[scale(F[i],6-i) for i in range(6)]
    M=[[zero]*5 for _ in range(5)]
    for i in range(6):
        for j in range(i):
            c=add(mul(a[i],b[j]),neg(mul(a[j],b[i])))
            for k in range(i-j):
                M[i-1-k][j+k]=add(M[i-1-k][j+k],c)
    return det(M)
bits=512
base=1<<bits
def enc(a):
    x=zero
    for i,v in a.items():
        assert 0<=i<=10
        t=v*12
        assert t.a.denominator==1 and t.b.denominator==1
        assert max(abs(t.a),abs(t.b))<4096
        x=add(x,(int(t.a)<<(i*bits),int(t.b)<<(i*bits)))
    return x
def dec(x):
    out=[]
    for i in range(101):
        a,b=((t+base//2)%base-base//2 for t in x)
        out.append((a,b));x=((x[0]-a)//base,(x[1]-b)//base)
    assert x==zero
    return out
def exact(co):
    # degree at most 20 in the pencil parameter
    values=[]
    for t in range(21):
        Q=[add(u,scale(add(scale(v,2),scale(w,t)),t)) for u,v,w in zip(*co)]
        values.append(bez(Q))
    coeff=[]
    for d in range(1,22):
        coeff.append(values[0])
        diff=[add(y,neg(x)) for x,y in zip(values,values[1:])]
        assert all(not u%d and not v%d for u,v in diff)
        values=[(u//d,v//d) for u,v in diff]
    M=[]
    for j in range(20,-1,-1):
        M=[add(x,neg(scale(y,j))) for x,y in zip([zero]+M,M+[zero])]
        M[0]=add(M[0],coeff[j])
    return [dec(row) for row in M]
def get(idx,l,P):
    se.start()
    m=lo.solve(l,P);assert len(m)==2
    co=[[enc(x) for x in lo.norm(l,P,a,b)] for a,b in ((m[0],m[0]),(m[0],m[1]),(m[1],m[1]))]
    return exact(co)
def shift_t(M,t):
    if t is None:return M[::-1]
    t=K(t) if not isinstance(t,K) else t
    t=(int(6*t.a),int(6*t.b))
    powers=[(1,0)]
    for i in range(1,21):powers.append(mul(powers[-1],t))
    out=[]
    for i in range(21):
        r=[zero]*101
        for j in range(i,21):
            u=scale(powers[j-i],comb(j,i)*6**(20-j+i))
            for k,x in enumerate(M[j]):
                if x!=zero:r[k]=add(r[k],mul(u,x))
        out.append(r)
    return out
def red(z):return (z[0]+zeta*z[1])%q
def shift_s(row,x):
    if x is None:return row[::-1]
    if not isinstance(x,tuple):x=(x,0)
    if x==zero:return row[:]
    powers=[(1,0)]
    for j in range(100):powers.append(mul(powers[-1],x))
    out=[zero]*101
    for j,v in enumerate(row):
        if v!=zero:
            for i in range(j+1):
                out[i]=add(out[i],mul(scale(v,comb(j,i)),powers[j-i]))
    return out
def order(row):
    return next((i for i,w in enumerate(row) if w!=zero),101)
def support(M,x):
    pts=[];ordin=[]
    for j,r in enumerate(M):
        if not any(w!=zero for w in r):continue
        c=shift_s(r,x);i=order(c)
        ordin.append((i,j,red(c[i])))
        if not pts or pts[-1][0]>i:
            while len(pts)>1 and Fraction(j-pts[-1][1],pts[-1][0]-i)<=Fraction(pts[-1][1]-pts[-2][1],pts[-2][0]-pts[-1][0]):
                pts.pop()
            pts.append((i,j))
    edges=[]
    for (i,j),(a,b) in zip(pts,pts[1:]):
        T=[0]*(1+i-a)
        for ii,jj,u in ordin:
            if a<=ii<=i and (jj-j)*(i-a)==(b-j)*(i-ii):T[ii-a]=u
        val=sc.ram(T) if T[0] and T[-1] else -1
        edges.append((i,a,Fraction(b-j,i-a),T,val))
    return pts,edges
def test(M,t):
    M=shift_t(M,t)
    j=next(j for j,r in enumerate(M) if any(v!=zero for v in r))
    row=M[j]
    f=sp.trim([red(x) for x in row])
    assert f
    cnt=sc.ram(f);cnt+=cnt%2
    print('  t',t,'j',j,'odd',cnt,'degree',len(f)-1,'gcd',sp.degree(sp.gcd(f,sp.dep(f))))
    for x in [0,1,-1,None]:
        pts,ed=support(M,x)
        if not ed:continue
        print('    disk',x,'pts',pts,'edges',[(e[2],e[-1]) for e in ed])
        val=sum(max(e[-1],0) for e in ed)+pts[-1][0]%2
        cnt+=max(0,val-pts[0][0]%2)
    print('  new',cnt)
    return cnt

lam=K(1,2)
targets={60:[0,None],449:[1,-1,None],450:[0],451:[0,1,-1],460:[1,-1,lam*Fraction(1,3)],461:[1+lam,1-lam],462:[0,(1-lam)*Fraction(1,2),(-1-lam)*Fraction(1,2)]}
if __name__=='__main__':
    sc.prime(q)
    for idx,(l,P) in sf.families().items():
        if idx==52:continue
        print(idx)
        M=get(idx,l,P)
        for t in targets[idx]:test(M,t)
