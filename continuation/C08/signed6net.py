"""Newton survey of the sole net for k=6."""
import signed6families as sf
import signed6low as lo
import signed6exact as se
import signed6scan as sc
import signed_pure as sp
from fractions import Fraction as Fr
from math import comb,gcd
from functools import reduce
def det(M):
    prev={0:1}
    for row in M:
        new={}
        for mask,x in prev.items():
            for j,y in enumerate(row):
                if mask>>j&1:continue
                k=mask+(1<<j)
                new[k]=new.get(k,0)+(x*y if bin(mask>>j).count('1')%2==0 else -x*y)
        prev=new
    return prev[(1<<len(M))-1]
def bez(F):
    a=[F[i]*i for i in range(1,7)]
    b=[F[i]*(6-i) for i in range(6)]
    M=[[0]*5 for _ in range(5)]
    for i in range(6):
        for j in range(i):
            c=a[i]*b[j]-a[j]*b[i]
            for k in range(i-j):
                M[i-1-k][j+k]+=c
    return det(M)
bits=336
base=1<<bits
def enc(a):
    n=0
    for i,v in a.items():
        assert not v.b and v.a.denominator==1 and abs(v.a)<32 and i<=8
        n+=int(v.a)<<(bits*i)
    return n
def dec(n):
    v=[]
    for i in range(81):
        t=(n+base//2)%base-base//2
        v.append(t);n=(n-t)//base
    assert not n
    return v
def interp(vals):
    a=[]
    for d in range(1,len(vals)+1):
        a.append(vals[0]);diff=[v-u for u,v in zip(vals,vals[1:])]
        assert not any(u%d for u in diff)
        vals=[u//d for u in diff]
    Z=[]
    for j in range(len(a)-1,-1,-1):
        Z=[x-j*y for x,y in zip([0]+Z,Z+[0])]
        Z[0]+=a[j]
    return Z
def universal(net=None):
    se.start()
    l,P=sf.families()[52] if net is None else net
    M=lo.solve(l,P);assert len(M)==3
    co=[[enc(v) for v in lo.norm(l,P,x,y)] for x in M for y in M]
    b=[]
    for p in range(21):
        r=[]
        for q in range(21):
            v=[1,p+q,p-q]
            w=[x*y for x in v for y in v]
            f=[sum(x*y for x,y in zip(t,w)) for t in zip(*co)]
            r.append(bez(f))
        b.append(interp(r))
    R={}
    for j,c in enumerate(zip(*b)):
        for i,t in enumerate(interp(list(c))):
            if t:R[i,j]=dec(t)
    assert all(i+j<=20 for i,j in R)
    g=reduce(gcd,[x for c in R.values() for x in c])
    return {(i,j):[x//g for x in c] for (i,j),c in R.items()}
def save(R):
    with open('signed6net.tbl','w') as f:
        for (i,j),c in sorted(R.items()):print(i,j,*c,file=f)
def read():
    return {(i,j):c for i,j,*c in (list(map(int,row.split())) for row in open('signed6net.tbl'))}
def coord(R,mode):
    # variables A,p,q with B=p+q, C=p-q. A*p*q required nonzero.
    T={}
    for (i,j),r in R.items():
        for h,k,c in mode(i,j):
            if not c:continue
            a=T.setdefault((h,k),[0]*81)
            for b,v in enumerate(r):a[b]+=v*c
    return {a:v for a,v in T.items() if any(v)}
def change(R,num):
    if num==0:return R
    if num==1:return coord(R,lambda i,j:((i,k,comb(j,k)) for k in range(j+1)))
    if num==2:return coord(R,lambda i,j:((i,20-i-j,1),))
    if num==3:return coord(R,lambda i,j:((i,k,comb(j,k)*(-1)**(20-i-j-k)) for k in range(20-i-j+1)))
def shift_s(R,x):
    if x is None:return {k:v[::-1] for k,v in R.items()}
    if x==0:return R
    b=[[(i,comb(j,i)*x**(j-i)) for i in range(j+1)] for j in range(81)]
    out={}
    for k,r in R.items():
        c=[0]*81
        for j,v in enumerate(r):
            if v:
                for i,u in b[j]:c[i]+=u*v
        out[k]=c
    return out
def order(a):return next((i for i,v in enumerate(a) if v),len(a))
def chart(R,val):
    # returns lower hull as a function of s and relative valuation val of q, normalized p valuation 1
    heights={}
    for (i,j),r in R.items():
        h=i+j*val;t=order(r)
        if t not in heights or heights[t][0]>h:heights[t]=(h,[])
        if heights[t][0]==h:heights[t][1].append((i,j,r[t]))
    pts=[]
    for t in sorted(heights,reverse=True):
        h,ids=heights[t]
        if pts and pts[-1][1]>=h:
            while pts and h<=pts[-1][1]:pts.pop()
        while len(pts)>=2:
            a,b,_=pts[-2];c,d,_=pts[-1]
            if (h-d)*(a-c)>(d-b)*(c-t):break
            pts.pop()
        pts.append((t,h,ids))
    E=[]
    for (i,u,_),(a,v,_) in zip(pts,pts[1:]):
        H={k:t[1] for k,t in heights.items() if a<=k<=i and (t[0]-u)*(i-a)==(i-k)*(v-u)}
        E.append((i,a,(v-u)/(i-a),H))
    return pts,E
def scan(R,q=37):
    sc.prime(q)
    for x in [0,1,-1,None]:
        T=shift_s(R,x)
        print('center',x)
        for val in map(Fr,[Fr(1,4),Fr(1,2),1,2,4]):
            pts,E=chart(T,val)
            print(' ratio',val,[(i,h,[(a,b,c%q) for a,b,c in ids]) for i,h,ids in pts])
if __name__=='__main__':
    R=universal();save(R)
    print('net coefficients',len(R))
    for i in range(3):
        U=change(R,i)
        print('case',i)
        scan(U)
def scorer(R,centers,val,q=37,rat=1):
    n,m=val.numerator,val.denominator
    a,b=next((a,(1+n*a)//m) for a in range(m) if (1+n*a)%m==0)
    # m*b - n*a = 1
    def value(terms):
        return sum(pow(rat,a*i+b*j,q)*v for i,j,v in terms)%q
    w=min(i*m+j*n for i,j in R)
    S=sp.trim([value([(i,j,r[k]) for (i,j),r in R.items() if i*m+j*n==w]) for k in range(81)])
    if not S:return None
    out=sc.ram(S);out=[out+out%2]
    for x,T in centers.items():
        pts,ed=chart(T,val)
        order0=0
        if x is None:order0=81-len(S)
        else:
            b0=S[:]
            while b0:
                b0,r=sp.div(b0,[(-x)%q,1])
                if r:break
                order0+=1
        cc=0
        for i0,i1,r,H in ed:
            P=sp.trim([value(H.get(k,[])) for k in range(i1,i0+1)])
            if not P:continue
            while P and not P[0]:P=P[1:]
            if P:cc+=sc.ram(P)
        # At most need parity correction: total odd roots in this disk agrees with order0 mod 2.
        cc+=(order0-cc)%2
        out.append(cc-order0%2)
    return tuple(out)
def runs(q=37):
    sc.prime(q)
    R0=read()
    from collections import Counter
    for i in range(3):
        R=change(R0,i)
        print('case',i)
        cent={x:shift_s(R,x) for x in [0,1,-1,None]}
        for v in [Fr(1,4),Fr(1,2),Fr(2,3),Fr(1),Fr(2),Fr(4)]:
            t=Counter(scorer(R,cent,v,q,r) for r in range(1,q))
            print('  ',v,t)
            if any(a is None or sum(a)<=12 for a in t) and len(t)>1:
                print('      bad',[(r,x) for r in range(1,q) for x in [scorer(R,cent,v,q,r)] if x is None or sum(x)<=12])
