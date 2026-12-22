# F=Q3(a), a^4=3, F'=F(i), i^2=-1, pi=i*a^2, mod a^7
from itertools import product
from functools import lru_cache
from collections import Counter
def add(*a):return tuple(sum(v)%3 for v in zip(*a))
def neg(a):return tuple((-x)%3 for x in a)
def lin(i,a):return tuple(i*x%3 for x in a)
def sub(a,b):return add(a,neg(b))
F=range(3)
def U(*r):return tuple((r[k] if k<len(r) else 0)%(9 if k<6 else 3) for k in range(8))
def plus(x,y):return U(*(r+s for r,s in zip(x,y)))
def times(x,k):return U(*(r*k for r in x))
def minus(x,y):return U(*(r-s for r,s in zip(x,y)))
def mul(x,y):
    z=[0]*16
    for i,b in enumerate(x):
        if b:
            for j,c in enumerate(y):
                if i%2 and j%2:z[i+j-2]-=b*c
                else:z[i+j]+=b*c
    return U(*(z[i]+3*z[i+8] for i in range(8)))
def shift(x,k):
    y=[0]*(2*k)+list(x)+[0]*(8-2*k if k<4 else 0)
    return U(*(y[i]+3*(y[i+8] if i+8<len(y) else 0) for i in range(8)))
one=U(1)
def exp(x,k):
    if k<0:k%=216
    y=one
    while k:
        if k%2:y=mul(x,y)
        x=mul(x,x);k//=2
    return y
def val(x):
    for j in range(7):
        if (x[2*(j%4)]//(3 if j>=4 else 1))%3 or (x[2*(j%4)+1]//(3 if j>=4 else 1))%3:return j
    return 7
def digit(x,j):
    return tuple((x[2*(j%4)+k]//(3 if j>=4 else 1))%3 for k in range(2))
def ffmul(x,y):
    a,b=x;c,d=y
    return (a*c-b*d)%3,(a*d+b*c)%3
def ffinv(x):
    a,b=x;k=(a*a+b*b)%3
    assert k
    return (a*k%3,-b*k%3)
def ffscale(k,x):return tuple(k*v%3 for v in x)
ff=list(product(F,repeat=2))
ffunit=ff[1:]
sqrt={ffmul(x,x):x for x in ff}
def ratio(n):return mul(plus(one,shift(U(0,1),n)),exp(minus(one,shift(U(0,1),n)),-1))
ζ=U(4,0,0,0,0,5)
β=ratio(6)
gens=[plus(one,shift(one,j)) for j in [1,2,4,5]] + [ratio(1),ζ,ratio(4),ratio(5),β]
def unit(x):
    a=one
    for k,g in zip(x[1:],gens):
        if k:a=mul(a,g)
        if k==2:a=mul(a,g)
    return a
def cls(x):
    # remove residue by Teichmueller
    r=digit(x,0)
    assert r!=(0,0)
    x=mul(x,exp(U(*ffinv(r)),9))
    out=[0]*10
    for j,idx in ((1,1),(2,2),(3,0),(4,3),(5,4),(6,0)):
        b,c=digit(x,j)
        if idx:
            k=(c*2)%3
            assert digit(gens[idx-1],j)==(1,0) and digit(gens[idx+3],j)==(0,2)
            out[idx]=b;out[idx+4]=k
            if b:x=mul(x,powtab[idx-1][b])
            if k:x=mul(x,powtab[idx+3][k])
        elif j==3:
            if b or c:x=mul(x,exp(plus(one,shift(U(-b,c),1)),3))
        else:
            out[9]=2*c%3
    return tuple(out)
powtab=[[one,exp(g,-1),exp(g,-2)] for g in gens]
zero=(0,)*10
vecs=[r+zero[5:] for r in product(F,repeat=5)]
anti=[zero[:5]+r for r in product(F,repeat=5)]
U9=(2,)+zero[1:]
def lab(j,r):return (2,0,0,j,0,0,1,0,0,r)
def twist(j,r):return (2,0,0,j,0,0,0,0,0,0),(0,0,0,0,0,0,1,0,0,r)
def points(t):
    v=t[0]
    base=unit(t)
    for n in range(v,7,3):
        for p in products[n]:
            rhs=shift(mul(base,p),n)
            disc=plus(one,times(rhs,4))
            valn=val(disc)
            if valn>=7 or valn%2:continue
            d=valn//2
            lead=digit(disc,valn)
            if lead not in sqrt:continue
            x=shift(U(*sqrt[lead]),d)
            inv=ffinv(ffscale(2,sqrt[lead]))
            for i in range(2*d+1,7):
                k=digit(minus(disc,mul(x,x)),i)
                if any(k):x=plus(x,shift(U(*ffmul(k,inv)),i-d))
            assert mul(x,x)==disc
            for sign in (1,-1):
                H=times(minus(times(x,sign),one),5)
                if val(H):continue
                yield H,n
            # If d>0 the label and H(H+1) are units, so agreement through grade 6 suffices.
products={}
for j in range(7):
    ls=[]
    # prescribe first digit and one high digit
    for q in ff:
        for t in ffunit:
            if j>=4 and any(q):continue
            p=U(*t,*q)
            ls.append(exp(p,3))
    products[j]=ls
def wid(H,compress=False):
    L={zero}
    for h in H:
        if h not in L:
            L=L|{add(x,h) for x in L}|{sub(x,h) for x in L}
    return L
@lru_cache(None)
def W(t):
    L=wid([t])
    for H,n in points(t):
        x=cls(H)
        if x not in L:
            L=L|{add(y,x) for y in L}|{sub(y,x) for y in L}
            if len(L)==243:return L
    return L
if __name__=='__main__':
    for h in vecs+anti:
        assert cls(unit(h))==(0,)+h[1:],h
    print('basis checked')
    assert all(len(W(t))==243 for t in vecs)
    print('dimensions',Counter(len(W(t)) for t in vecs))
    for r in F:
        w=twist(0,r)[1]
        assert all(len(W(add(t,w)))==243 for t in vecs)
        print('paired dim',r,Counter(len(W(add(t,w))) for t in vecs))
