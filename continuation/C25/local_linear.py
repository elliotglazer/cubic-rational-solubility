"""Finite Q_3(zeta) unit labels in the d=2 boundary case."""
from itertools import product

def mul(x,y):
    a,b=x;c,d=y
    return ((a*c-3*b*d)%27,(a*d+b*c)%27)
def add(x,y):
    return tuple((a+b)%27 for a,b in zip(x,y))
def powr(x,n):
    r=(1,0)
    for _ in range(n):r=mul(r,x)
    return r

# Kummer labels (valuation, ζ, 1+λ², 1+λ³).
def units():
    out={}; inv={}
    for r,g,t in product(range(3),repeat=3):
        u=mul(mul(powr((-14,14),r),powr((-2,0),g)),powr((1,-3),t))
        inv[(r,g,t)]=u
        for s in [-1,1]:
            out[(u[0]*s%9,u[1]*s%9)]=(r,g,t)
    assert len(out)==54
    return out,inv
unit,represent=units()

def label(u):
    return unit[(u[0]%9,u[1]%9)]
def plus(x,y):return tuple((a+b)%3 for a,b in zip(x,y))
def times(n,x):return tuple((n*a)%3 for a in x)
def minus(x,y):return plus(x,times(-1,y))
def cup(x,y):
    v,r,g,t=x; V,R,G,T=y
    return (v*T-t*V+g*R-r*G)%3

def span(B):
    W={(0,0,0,0)}
    for x in B:W={plus(y,times(k,x)) for y in W for k in range(3)}
    return W

def elliptic(B):
    v,r,g,t=B
    assert v
    # B U(U-1) = λ³, B valuation v=1,2. Solve U near 1.
    R=mul(powr((0,1),3-v),represent[tuple(-z%3 for z in (r,g,t))])
    x=(0,0)
    for j in range(8):x=add(R,mul((-1,0),mul(x,x)))
    U=add(x,(1,0)); y=(0,)+label(U)
    assert not cup(B,y) and any(y)
    return span([B,y])
nonunits=[(v,r,g,t) for v in [1,2] for r,g,t in product(range(3),repeat=3)]
K={B:elliptic(B) for B in nonunits}
zero=(0,)*4
positive=[(0,r,0,t) for r,t in product(range(3),repeat=2)]
negative=[(0,0,g,0) for g in range(3)]
theta=positive[1]

def possible(b,g,p):
    choices=[]
    for C in nonunits:
        tau=plus(C,g)
        m,n=plus(minus(C,g),b),minus(minus(C,g),b)
        E1=plus(tau,p); E2=minus(tau,p)
        for c in K[times(-1,C)]:
            if not (minus(c,b) in K[E1] and plus(c,b) in K[E2]):continue
            if not (minus(p,c) in K[m] and plus(p,c) in K[n]):continue
            for yt in K[times(-1,C)]:
                for ym in K[m]:
                    yr=minus(ym,yt)
                    if minus(yr,yt) not in K[n]:continue
                    assert not cup(yr,p) and cup(yr,b)==cup(yt,g)
                    a=c[0]*C[0]%3
                    f=a*yr[0]%3
                    test=yr+yt+(cup(yr,c),cup(yt,c),cup(yr,tau),cup(yt,tau),cup(yr,yt),f)
                    choices.append((test,C,c,a))
    return choices

def rank(rows):
    basis={}
    for v in rows:
        for i in range(len(v)):
            if v[i]:
                if i in basis:v=minus(v,times(v[i],basis[i]))
                else:
                    basis[i]=times(v[i],v);break
    return len(basis)

if __name__=='__main__':
    tally={}
    for b,g,p in product(positive,negative,positive):
        if theta not in span([b,p]):continue
        choices=possible(b,g,p)
        values={a for (t,C,c,a) in choices if t[0]}
        tests=[t for t,*_ in choices]
        nonzero=rank(tests)>rank([t[:-1] for t in tests])
        key=(tuple(sorted(values)),nonzero)
        tally[key]=tally.get(key,0)+1
        if nonzero:
            print('adjustable',b,g,p,'slopes',values)
    print(tally)
