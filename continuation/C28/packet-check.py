"""Independent finite checks of packet lattice, graph ranks and private pairing blocks.
This script uses integer pairs a+b*lambda, lambda^2=-3. No p-adic precision cuts.
"""
from itertools import product
from random import Random
from fractions import Fraction

rng = Random(281223)
def add(x, y):
    return (x[0]+y[0], x[1]+y[1])
def neg(x):
    return (-x[0], -x[1])
def mul(x, y):
    return (x[0]*y[0]-3*x[1]*y[1], x[1]*y[0]+x[0]*y[1])
def conj(x):
    return (x[0], -x[1])
def scale(x, m):
    return (x[0]*m, x[1]*m)
def power(i):
    a, b = divmod(i, 2)
    v = Fraction(-3)**a
    return (0, v) if b else (v, 0)
def times(x, i):
    return mul(x, power(i))
def pair(x, y, gram):
    return tuple(sum(row) for row in zip(*[scale(mul(conj(a), b), n)
                         for a,b,n in zip(x,y,gram)]))
def zero(x):
    return x == (0, 0)
def residue(x):
    a, b = map(Fraction, x)
    assert a.denominator == b.denominator == 1
    return int(a)%3
def intval():
    return rng.randrange(-29,30), rng.randrange(-29,30)
def graph(x,b):
    m,p,q,r,s=x
    f,g=times(p,-1),times(q,-b)
    return m,f,g,add(f,times(r,1)),add(g,times(s,b))
def projected(x,b):
    m,f,g,F,G=x
    # Multiply by lambda. Then express (g,G) in U,V.
    return (times(m,1),times(f,1),times(g,b),times(add(G,neg(g)),2-b),
            times(F,1))
def packet(x,b):
    m,f,u,v=x
    return m,f,times(u,1-b),(0,0),add(times(u,1-b),times(v,b-1))
checks=0
for b in range(2,14):
    for ue,uf,ug in product((-1,1), repeat=3):
        gram=(ue,uf,ug,-uf,-ug)
        g=uf*ue
        c=(-1)**b*ug*ue
        for _ in range(15):
            x=tuple(intval() for _ in range(5))
            y=tuple(intval() for _ in range(5))
            m,p,q,r,s=x
            assert projected(graph(x,b),b)==(times(m,1),p,q,times(s,2),add(p,times(r,2)))
            raw=pair(graph(x,b),graph(y,b),gram)
            M,P,Q,R,S=map(residue,y)
            a,t,u,v,w=map(residue,x)
            assert (ue*residue(raw)-a*M-g*(t*R+v*P)+c*(u*S+w*Q))%3==0
            pkt=pair(packet(x[:4],b),packet(y[:4],b),gram)
            assert (ue*residue(pkt)-a*M-g*t*P-c*(u*R+v*Q))%3==0
            checks+=1
print("Exact lattice and form tests", checks)

def rank(rows):
    m=[list(a) for a in rows]
    h=0
    if not m: return 0
    for k in range(len(m[0])):
        p=next((i for i in range(h,len(m)) if m[i][k]%3),None)
        if p is None: continue
        m[p],m[h]=m[h],m[p]
        a=pow(m[h][k]%3,-1,3)
        m[h]=[(a*x)%3 for x in m[h]]
        for i in range(h+1,len(m)):
            m[i]=[(x-m[i][k]*y)%3 for x,y in zip(m[i],m[h])]
        h+=1
    return h

def skew(m,i,j,a):
    m[i][j]=a%3
    m[j][i]=-a%3
checks=0
for s,t,c0 in product(range(3), range(6), range(4)):
    for j,dM in product(range(3),(-3,1,5)):
        # b: number of extra rows in B, using h=0, z0=t+j.
        b=28+(j+c0)%2
        n=3-dM-j-t+b
        residual=n-s-t-s-c0
        assert residual>=0 and residual%2==0
        # Order additive side modulo torsion by nu, their partners,
        # V gamma, modified mu, ordinary private and c0 reserved private.
        size=n+t
        assert size==3-j+b-dM
        M=[[0]*size for _ in range(size)]
        for i in range(s):
            skew(M,i,i+s,1)
            for k in list(range(i+1,s))+list(range(2*s,2*s+2*t)):
                skew(M,i,k,rng.randrange(3))
        block=2*s
        for i in range(t):
            skew(M,block+i,block+t+i,rng.choice([1,2]))
            for k in range(i+1,t):
                skew(M,block+i,block+k,rng.randrange(3))
                skew(M,block+i,block+t+k,rng.randrange(3))
        for i in range(block+2*t,size-c0,2):
            skew(M,i,i+1,1)
        assert rank(M)==size-c0
        for cprime in range(c0,4):
            for l in range(cprime-c0+1):
                if (cprime-l-c0)%2: continue
                assert (2-j+b-cprime-l)%2==0
        checks+=1
print("Alternating blocks with modified and unmodified pairs", checks)

# Transfer: phi(gh)=phi(g)+phi(h)+r(g)u(h).
# On H=ker u, conjugation by s has a linear progression of readings.
def prod(x,y):
    a,b,d=x
    A,B,D=y
    return ((a+A)%3,(b+B)%3,(d+D+a*B)%3)
def inv(x):
    a,b,d=x
    return -a%3,-b%3,(-d+a*b)%3
checks=0
for r,u,z,a,d in product(range(3),repeat=5):
    if not u: continue
    s=(r,u,z)
    assert prod(s,prod(s,s))==(0,0,0)
    h=(a,0,d)
    total=0
    for i in range(3):
        total+=h[2]
        h=prod(prod(s,h),inv(s))
    assert total%3==0
    checks+=1
print("Class-two transfer tests",checks)
