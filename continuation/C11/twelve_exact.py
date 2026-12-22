"""Exact identities over the Eisenstein integers for the degree-12 residue test."""
from nine_w import add,sub,mul,scale,norm,zero,one,unit,row,det,strip,div
from math import gcd
from ast import literal_eval
from itertools import product
from functools import reduce,cache
from collections import Counter

def trim(a):
    while a and a[-1]==zero:a.pop()
    return a
def plus(a,b):
    if len(a)<len(b):a,b=b,a
    return trim([add(x,y) for x,y in zip(a,b)]+a[len(b):])
def scal(a,b):
    return [scale(x,b) for x in a] if b else []
def diff(a,b):return plus(a,scal(b,-1))
def prod(a,b):
    if not a or not b:return []
    c=[zero]*(len(a)+len(b)-1)
    for i,(x,y) in enumerate(a):
        if not x and not y:continue
        for j,(z,w) in enumerate(b):
            v,t=c[i+j]
            c[i+j]=v+x*z-y*w,t+x*w+y*z-y*w
    return trim(c)
def ev(a,s):
    x=y=0
    for t,u in reversed(a):x=x*s+t;y=y*s+u
    return (x,y)
def normgcd(a):return gcd(*(norm(x) for x in a))
def maxdeg(v):return max(map(len,v))-1
def conj(t):return (t[0]-t[1],-t[1])
@cache
def signed(s,i):
    D=1-s*s
    z=-D if i<3 else s+1 if i<6 else s-1 if i<9 else 0
    return scale(unit[i%3],z), (s if i<3 else 1,0)
def check(r,AB,Q):
    m=sum(map(abs,r))
    A0=(m+4)//2
    D=maxdeg(AB); H=maxdeg(Q);r0=sum(map(abs,r[:3]))
    limit=max(D+10+8+11*(max(map(abs,r))-1),2*D+H+r0+max(12,m+3))
    assert len(AB)==m+1 and len(Q)==5
    for s in range(2,limit+3):
        ab=[ev(a,s) for a in AB];q=[ev(a,s) for a in Q]
        # The cofactor relation interpolates every signed point, with multiplicity.
        for i,t in enumerate(r):
            for j in range(abs(t)):
                if s>D+10+8+11*j+2:continue
                coeff=row(s,m+1,i,1 if t>0 else -1,j)
                assert len(coeff)==len(ab)
                assert reduce(add,(mul(x,y) for x,y in zip(ab,coeff)),zero)==zero
        A=ab[:A0+1]; B=ab[A0+1:]
        E=(1-s*s)**3; C=3*(s*s+2)*s
        F=[(x,0) for x in (E*E,0,0,-2*E*C,0,0,C*C,0,0,4*s**3)]
        lhs=diff(prod(A,A),prod(F,prod(B,B)))
        lead=lhs[m+4] if len(lhs)>m+4 else zero
        assert len(lhs)<=m+5
        rhs=q
        for i,t in enumerate(r):
            for j in range(abs(t)):rhs=prod(rhs,list(signed(s,i)))
        assert prod(scal(lhs,s**r0),[q[4]])==prod(rhs,[lead]),(r,s)
    # Are the norm contents primitive away from small primes?
    return (strip(normgcd([x for a in AB for x in a])),strip(normgcd(Q[4])))
def discrim(Q):
    e,d,c,b,a=Q
    # 27 Disc = 4 I^3 - J^2, binary quartic.
    I=plus(scal(prod(a,e),12),diff(prod(c,c),scal(prod(b,d),3)))
    J=plus(scal(prod(c,prod(a,e)),72),scal(prod(c,prod(b,d)),9))
    J=diff(J,scal(plus(prod(a,prod(d,d)),prod(e,prod(b,b))),27))
    J=diff(J,scal(prod(c,prod(c,c)),2))
    return diff(scal(prod(I,prod(I,I)),4),prod(J,J))
def divide_linear(f,t):
    if not f:return [],zero
    Q=[zero]*(len(f)-1)
    x=zero
    for i in range(len(f)-1,-1,-1):
        x=add(f[i],scale(x,t))
        if i:Q[i-1]=x
    return Q,x
def strip_f(f):
    f=f[:];mult=[]
    for s in (0,1,-1):
        a=0
        while f:
            q,r=divide_linear(f,s)
            if r!=zero:break
            f=q;a+=1
        mult.append(a)
    return f,mult
def gcdmod(f,p=1000000009,z=115381398):
    h=[(x+y*z)%p for x,y in f]
    g=[(i*v)%p for i,v in enumerate(h) if i]
    while g and not g[-1]:g.pop()
    while g:
        inv=pow(g[-1],-1,p)
        while len(h)>=len(g):
            w=h[-1]*inv%p
            for j,a in enumerate(g):h[j+len(h)-len(g)]=(h[j+len(h)-len(g)]-a*w)%p
            while h and not h[-1]:h.pop()
        h,g=g,h
    return len(h)-1
def load():
    return [(tuple(map(int,row.split())),*literal_eval(pair)) for row,pair in zip(open('twelve.in'),open('twelve_rec.dat'))]
if __name__=='__main__':
    count=Counter();degcount=Counter();disc=Counter()
    for i,(r,ab,q) in enumerate(load()):
        if not q:continue
        count[check(r,ab,q)]+=1
        degcount[maxdeg(q)]+=1
        if maxdeg(q)<=14:
            f,m=strip_f(discrim(q))
            g=gcdmod(f)
            disc[len(f)-1,g]+=1
            print('tuple',i,'h',maxdeg(q),'disc',len(f)-1,'gcd degree',g,'fixed',m)
    print('norm contents (AB, q4)',count)
    assert count==Counter({(1,1):288,(79,6241):1}) and pow(3,26,79)==23
    print('heights',degcount)
    print('disc/gcd degree',disc)
