"""Scalar first spaces over H=Q3(zeta9), pi=zeta9-1, modulo pi^10."""
from itertools import product

N=10
ONE=1
PI=3
MODULUS=3**N
negatives=None


def reduce(a):
    a=list(a)+[0]*(N-len(a))
    for j in range(N):
        carry,a[j]=divmod(a[j],3)
        if j+6<N:a[j+6]-=carry
        if j+9<N:a[j+9]+=carry
    return sum(x*3**i for i,x in enumerate(a[:N]))


def digits(a):return [(a//3**i)%3 for i in range(N)]


def mul(a,b):
    out=[0]*N
    for i,c in enumerate(digits(a)):
        if c:
            for j,d in enumerate(digits(b)[:N-i]):out[i+j]+=c*d
    return reduce(out)


def plus(a,b):
    return reduce([c+d for c,d in zip(digits(a),digits(b))])


def power(a,n):
    r=ONE
    for _ in range(n):r=mul(r,a)
    return r


def negative(a):return reduce([-x for x in digits(a)])


def add(a,b,r=1):
    return tuple((x+r*y)%3 for x,y in zip(a,b))


zero=(0,)*8
axis=lambda j:tuple(int(i==j) for i in range(8))
neg=lambda x:add(zero,x,-1)


def span(b):
    a={zero}
    for v in b:
        if v not in a:
            a |= {add(w,v) for w in a} | {add(w,v,-1) for w in a}
    return a


def basis(a):
    b=[]
    s={zero}
    for v in sorted(a):
        if v not in s:
            b.append(v)
            s=span(b)
    return b


def make():
    classes={ONE:zero,negative(ONE):zero}
    j=0
    for i in range(1,N):
        if i in (3,6):
            a=power(1+3**(i//3),3)
            y=zero
        else:
            j+=1
            a=1+3**i
            y=axis(j)
        a2=mul(a,a)
        new=dict(classes)
        for x,c in classes.items():
            new[mul(x,a)]=add(c,y)
            new[mul(x,a2)]=add(c,y,-1)
        assert len(new)==3*len(classes)
        classes=new
    return classes


def conjugation(classes):
    pi_bar=reduce([0]+[(-1)**j for j in range(1,N)])
    T=[add(axis(0),classes[pi_bar//3])]
    T.extend(classes[plus(ONE,power(pi_bar,j))] for j in (1,2,4,5,7,8,9))
    def conj(x):
        r=zero
        for i,t in enumerate(T):
            if x[i]:r=add(r,t,x[i])
        return r
    allc=list(product(range(3),repeat=8))
    assert all(conj(conj(x))==x for x in allc)
    pos={x for x in allc if conj(x)==x}
    negs={x for x in allc if conj(x)==neg(x)}
    assert len(pos)==len(negs)==81
    return pos,negs


def curves(classes,pos):
    D={x:{x} for x in pos}
    minusone=negative(ONE)
    for a,v in classes.items():
        for j in range(10):
            x=(a*3**j)%MODULUS
            if x%3==1:continue
            # x-1 for units with first digit 2, otherwise -1 times (1-x).
            if x%3==2: y=x-1
            else: y=plus(x,minusone)
            z=add(v,axis(0),j)
            c=neg(add(z,classes[y]))
            if c in D:D[c].add(z)
    return {c:span(S) for c,S in D.items()}


if __name__=='__main__':
    assert power(1+PI,9)==1 and power(1+PI,3)!=1
    classes=make()
    pos,negs=conjugation(classes)
    D=curves(classes,pos)
    assert all(len(S)==81 for S in D.values())
    A={c:S&negs for c,S in D.items()}
    from collections import Counter
    stats=Counter()
    for c in A:
        d=len(basis(A[c]))
        dm=len(basis(A[neg(c)]))
        inter=len(basis(A[c]&A[neg(c)]))
        stats[c[0],d,dm,inter]+=1
        if d-dm==1 and d-inter==1:print('ideal donor',c,d,dm)
    print(stats)
