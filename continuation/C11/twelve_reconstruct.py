from collections import Counter
from math import gcd,lcm,isqrt
from fractions import Fraction
from subprocess import check_output
from itertools import count
from sys import argv

def parse(lines):
    lines=iter(lines)
    p,z=map(int,next(lines).split())
    out=[]
    for line in lines:
        it=iter(map(int,line.split()))
        def polytuple():return [[next(it) for _ in range(next(it))] for _ in range(next(it))]
        out.append([polytuple(),polytuple()])
    return p,z,out
def primes():
    for p in count(1000000009,6):
        if all(p%i for i in range(3,isqrt(p)+1,2)):yield p
def one(p,orientation,n):
    with open('twelve.in') as f:data=check_output(['./twelve',str(p),str(orientation),str(n)],stdin=f)
    return parse(data.decode().splitlines())
def scan(V):
    for i in range(2):
        print(Counter(max(map(len,v[i]),default=0)-1 for v in V))
    print('no solution',[(i,len(a),len(q)) for i,(a,q) in enumerate(V) if not a or not q][:12])
def scalar(a,p):
    b,w,r,t=p,0,a,1
    while 2*r*r>p:
        q=b//r
        b,w,r,t=r,t,b-q*r,w-q*t
    if not t or 2*t*t>p or gcd(r,t)!=1:return None
    return Fraction(r,t)
def join_zetas(a,b,z1,z2,p,modp):
    if not isinstance(a,list):
        d=(a-b)*modp%p
        return ((a-d*z1)%p,d)
    if len(a)!=len(b):raise ValueError
    return [join_zetas(x,y,z1,z2,p,modp) for x,y in zip(a,b)]
def merge(a,b,prod,p,u):
    if isinstance(b,tuple):
        if a is None:return b
        return tuple(x+prod*((y-x)*u%p) for x,y in zip(a,b))
    if a is None:return b
    if len(a)!=len(b):raise ValueError
    return [merge(x,y,prod,p,u) for x,y in zip(a,b)]
def lift(xs,prod):
    den=1
    out=[]
    for poly in xs:
        P=[]
        for pair in poly:
            a,b=(scalar(t,prod) for t in pair)
            if a is None or b is None:return None
            den=lcm(den,a.denominator,b.denominator)
            if den**2>=prod:return None
            P.append((a,b))
        out.append(P)
    result=[[(a.numerator*(den//a.denominator),b.numerator*(den//b.denominator)) for a,b in P] for P in out]
    if max((abs(c)**2 for P in result for x in P for c in x),default=0)>=prod:return None
    return result
def recover(n,L):
    A=None;prod=1
    for p in primes():
        _,z1,v=one(p,0,n)
        _,z2,w=one(p,1,n)
        e=join_zetas(v,w,z1,z2,p,pow(z1-z2,-1,p))
        A=merge(A,e,prod,p,pow(prod,-1,p))
        prod*=p
        if prod.bit_length()>=L:break
    rec=[[lift(x,prod),lift(y,prod)] for x,y in A]
    print('bits',prod.bit_length())
    for i in range(2):
        print('failed',[(j,len(r[i] or [])) for j,r in enumerate(rec) if not r[i]][:20])
        print('bits of maximum',Counter(max((abs(c).bit_length() for P in r[i] or [] for x in P for c in x),default=0) for r in rec))
    return rec
if __name__=='__main__':
    if len(argv)<2:
        p,z,data=parse(open('twelve_f1.dat'));scan(data)
    else:
        rec=recover(int(argv[1]),int(argv[2]))
        with open('twelve_rec.dat','w') as f:
            for t in rec:print(repr(t),file=f)
