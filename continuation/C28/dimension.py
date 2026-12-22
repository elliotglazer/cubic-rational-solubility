"""Exact eigenspace dimensions on blowups of P^1 x P^1.
All ranks via fraction-free elimination over Z[zeta]."""
from itertools import product
from collections import Counter

def mul(x,y):
    a,b=x;c,d=y
    return a*c-b*d, a*d+b*c-b*d

def sub(x,y):
    return x[0]-y[0],x[1]-y[1]


def rank(rows):
    if not rows:return 0
    n=len(rows[0])
    i=0
    for j in range(n):
        p=next((k for k in range(i,len(rows)) if rows[k][j]!=(0,0)),None)
        if p is None:continue
        rows[i],rows[p]=rows[p],rows[i]
        for k in range(i+1,len(rows)):
            if rows[k][j]!=(0,0):
                rows[k]=[sub(mul(rows[i][j],x),mul(rows[k][j],y))
                         for x,y in zip(rows[k],rows[i])]
        i+=1
    return i


mu=((1,0),(0,1),(-1,-1))
def value(x,n,d):
    if x=='O':return (int(n==0),0)
    if x=='I':return (int(n==d),0)
    if isinstance(x,int):return mu[x*n%3]
    if x in ('F1','F2'):
        z=mu[int(x[1])*n%3]
        return z if n%2==0 else (-z[0],-z[1])
    raise ValueError(x)


def h1(r,s,P):
    a,b=r-2,s-2
    V=[[mul(value(x,i,a),value(y,j,b))
        for i,j in product(range(a+1),range(b+1))] for x,y in P]
    return max(0,r-1)*int(s==0)+max(0,s-1)*int(r==0)+len(P)-rank(V)


def minus(a,k=2):
    t=sum(a)
    V=[(-k)%3,(-k-t)%3,(-k-t)%3]
    H=[(x+k)%3 for x in a]
    r,s=sum(V)+2*t,sum(H)+2*t
    assert r%3==s%3==0
    r//=3;s//=3
    P=[(i,j) for i,j in product(range(3),repeat=2) if
       V[i]+H[j]+a[(i+j)%3]+a[(j-i)%3]>=6]
    if t>=6:
        P.extend(product('OI',repeat=2))
    return r,s,P,h1(r,s,P)


if __name__=='__main__':
    for k in range(3):
        print("k=",k)
        D=Counter()
        for a in product(range(3),repeat=3):
            r,s,P,h=minus(a,k)
            if h:
                print(a,r,s,P,h)
            D[h]+=1
        print(D)


def minus_full(a,k,m,n):
    V=[(-k-int(i!=0)*sum(a)-n*i)%3 for i in range(3)]
    H=[(x+k-m)%3 for x in a]
    C=[(x+m-n*i)%3 for i,x in enumerate(a)]
    L=[(x+n*i)%3 for i,x in enumerate(a)]
    r,s=sum(V)+sum(C)+sum(L),sum(H)+sum(C)+sum(L)
    assert r%3==s%3==0
    r//=3;s//=3
    P=[(i,j) for i,j in product(range(3),repeat=2) if
       V[i]+H[j]+C[(i+j)%3]+L[(j-i)%3]>=6]
    if sum(C)>=6:P.extend([('O','I'),('I','O')])
    if sum(L)>=6:P.extend([('O','O'),('I','I')])
    if not m and not n:assert minus(a,k)[3]==h1(r,s,P)
    return r,s,P,h1(r,s,P)


if __name__=='__main__':
    print("Twist coefficients (D,alpha,beta) and dimensions")
    for d,u,v in product(range(3),repeat=3):
        data=[]
        for a in product(range(3),repeat=3):
            r,s,P,h=minus_full(a,-d%3,-u%3,-v%3)
            if h:data.append((a,h))
        if data:print((d,u,v),sum(h for a,h in data),data)


def plus_full(a,k,m,n):
    V=[(-k+m-n*i-a[-i])%3 for i in range(3)]
    H=[(-k-m-n*i-a[i])%3 for i in range(3)]
    C=[a[-i] for i in range(3)]
    r,s=sum(V)+sum(C),sum(H)+sum(C)
    assert r%3==s%3==0
    r//=3;s//=3
    grid=('I',0,'O')
    P=[(grid[i],grid[j]) for i,j in product(range(3),repeat=2) if
       V[i]+H[j]+C[(j-i)%3]>=6]
    if sum(C)>=6:P.extend([('F1','F1'),('F2','F2')])
    return r,s,P,h1(r,s,P)


if __name__=='__main__':
    print("Plus twist coefficients (h,alpha,beta) and dimensions")
    for d,u,v in product(range(3),repeat=3):
        data=[]
        for a in product(range(3),repeat=3):
            r,s,P,h=plus_full(a,-d%3,-u%3,-v%3)
            if h:data.append((a,h))
        if data:print((d,u,v),sum(h for a,h in data),data)
