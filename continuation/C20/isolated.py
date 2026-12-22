"""Exploratory local Kummer calculations for an isolated pair at three."""
from itertools import product
from functools import lru_cache
# K = Q3(zeta_9), pi=1-zeta_9. Precision pi^10.
e=3
L=3*e+1
def encode(a):
    v=0
    for t in a[::-1]: v=v*3+t
    return v
def digits(a):
    return tuple(a//3**j%3 for j in range(L))
@lru_cache(None)
def plus(x,y):
    terms=[a+b for a,b in zip(digits(x),digits(y))]
    return reduce_pi(terms)
def reduce_pi(a):
    # 3 = pi^6*(-1+6pi^-1-15pi^-2+...) or exact relation
    # 3(1-3pi+6pi²-7pi³+5pi⁴-2pi⁵)=-pi⁶
    for j in range(L):
        c,a[j]=divmod(a[j],3)
        if c:
            for k,v in enumerate([9,-18,21,-15,6,-1],1):
                if j+k<L: a[j+k]+=c*v
    return encode(a)
@lru_cache(None)
def mul(x,y):
    a=digits(x);b=digits(y);p=[0]*L
    for i,s in enumerate(a):
        if s:
            for j,t in enumerate(b[:L-i]):
                if t:p[i+j]+=s*t
    return reduce_pi(p)
@lru_cache(None)
def neg(x): return reduce_pi([-i for i in digits(x)])
@lru_cache(None)
def power(x,n):
    if n<0: n%=2*3**(L-1)
    if n==0:return 1
    if n==1:return x
    y=power(x,n//2)
    y=mul(y,y)
    return mul(y,x) if n&1 else y
def prod(*items):
    r=1
    for item in items: r=mul(r,item)
    return r
def uniformizer(j): return 3**j if j<L else 0
Z=plus(1,neg(3))
assert power(Z,9)==1
assert power(Z,3)!=1
a=neg(power(Z,3))
assert plus(a,-0)%3==2 and plus(a,neg(1))==power(Z,6)
grades=[1,2,4,5,7,8,9]
def depth(x):
    if not x:return L
    j=0
    while x%3==0:j+=1;x//=3
    return j
@lru_cache(None)
def log_unit(x):
    assert x%3
    if x%3==2:x=neg(x)
    out=[]
    for j in range(1,L):
        c=x//3**j%3
        if j in grades:out.append(c)
        if c:
            u=1+3**j if j in grades else power(1+3**(j//3),3)
            x=prod(x,power(u,-c))
    assert x==1
    return tuple(out)
def add(*rows):return tuple(sum(ls)%3 for ls in zip(*rows))
def times(n,row):return tuple(n*x%3 for x in row)
def basis(rows):
    cols={}
    for row in rows:
        for i in sorted(cols):
            if row[i]:row=add(row,times(-row[i],cols[i]))
        if any(row):
            i=next(i for i,x in enumerate(row) if x)
            row=times(row[i],row)
            cols[i]=row
    return list(cols.values())
def pure(rows):
    rev=[r[7:]+r[:7] for r in rows]
    return [r[7:] for r in basis(rev) if not any(r[:7])]
def cube_units(j):
    return sorted({power(1+3*i,3)%(3**(L-j)) for i in range(9)})
def Kummer(C):
    c=log_unit(C)
    zero=times(0,c)
    E=[c]
    B=[c+zero,zero+c]
    for j in (3,6,9):
        for unit in cube_units(j):
            for sg in (1,2):
                z3=prod(uniformizer(j),unit)
                if sg==2:z3=neg(z3)
                t=0
                for n in range(5):
                    t=prod(z3,power(C,-1),power(plus(t,neg(1)),-1))
                E.append(log_unit(plus(t,neg(1))))
                # chart T near 0 or 1
                for s in [0,1]:
                    T=s
                    for n in range(5):
                        T=plus(s,prod(z3,power(C,-1),power(plus(T,neg(1-s)),-1),power(plus(T,neg(a)),-2)))
                    b=log_unit(plus(T,neg(a)))
                    y=log_unit(plus(T,neg(1-s)))
                    # e=2b-A-B = b+c ,  f=A-B.
                    f=times(1-2*s,add(times(-1,c),y,b))
                    B.append(b+f)
                # T near a
                v=0
                for n in range(5):
                    T=plus(a,v)
                    v=prod(z3,C,T,plus(T,neg(1)))
                T=plus(a,v)
                x=log_unit(T);y=log_unit(plus(T,neg(1)))
                B.append(add(c,x,y)+add(x,times(-1,y)))
                # T near infinity
                u=0
                for n in range(5):
                    u=prod(z3,C,plus(1,neg(u)),power(plus(1,neg(mul(a,u))),2))
                t=log_unit(plus(1,neg(mul(a,u))))
                v1=log_unit(plus(1,neg(u)))
                B.append(add(times(2,t),times(-1,v1))+times(-1,v1))
    E=basis(E);B=basis(B)
    return E,B
