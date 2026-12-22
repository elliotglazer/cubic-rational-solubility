"""Exact height bound for D0=2, both 3-adic cases."""
from collections import Counter
from itertools import combinations, product
from math import gcd, isqrt
from functools import lru_cache

def shape(p,j):
    for v in range(1,isqrt(p//3**j)+1):
        z2=p-3**j*v*v
        if isqrt(z2)**2==z2:return True
    return False

def normalized(P,Q):
    if not P or not Q or gcd(P,Q)!=1 or P+Q<=0:return False
    while P%27==0:P//=27
    return P%9==0 and P//9%9 in {Q%9,-Q%9}

@lru_cache(None)
def prime_table(limit):
    a=bytearray(b'\1')*(limit+1)
    for q in range(2,isqrt(limit)+1):
        if a[q]:a[q*q::q]=b'\0'*((limit-q*q)//q+1)
    return [q for q in range(2,limit+1) if a[q]]

def factor(n,primes):
    assert n>0
    for q in primes:
        if q*q>n:break
        if n%q:continue
        e=0
        while n%q==0:n//=q;e+=1
        yield q,e
    if n>1:yield n,1

@lru_cache(None)
def cubic_root(p):
    z=1;a=1
    while z==1:a+=1;z=pow(a,(p-1)//3,p)
    return z

def log(q,p):
    z=pow(q,(p-1)//3,p)
    assert z!=0
    if z==1:return 0
    return 1 if z==cubic_root(p) else 2

def dot(a,b):return sum(x*y for x,y in zip(a,b))%3


def inert_ok(f):return all(q%3!=2 or e%3==0 for q,e in f)

def unit_pairs(H,j,primes):
    # Use at least two small linear factors with an admissible divisor.
    cap=0
    while (cap+1)**3<=8*H:cap+=1
    admissible=[p for p in primes if p<=cap and shape(p,j)]
    assert len(admissible)<2 or cap<admissible[0]*admissible[1]
    hits=sorted(set(w for p in admissible for w in range(p,cap+1,p)))
    for x,y in combinations(hits,2):
        # m>n>0. The three signed factors u=m+n, v=2m-n, w=m-2n satisfy v=u+w.
        # Distinct tame primes occur on different factors, by the product bound.
        # We have |w| < min(u,v), with u != v.
        for u,v in [(x,y),(y,x),(y,y-x),(y,y+x),(y-x,y),(y+x,y)]:
            if (u+v)%3 or u%3==0:continue
            m=(u+v)//3;n=u-m
            if not m>n>0 or gcd(m,n)!=1:continue
            P=m**3+n**3+3*m*m*n-6*m*n*n
            Q=m**3+n**3-6*m*m*n+3*m*n*n
            if max(abs(P),abs(Q))>H:continue
            assert gcd(P,Q)==1 and P+Q==u*v*(v-u) and P*P+P*Q+Q*Q==3*(m*m-m*n+n*n)**3
            if P+Q<0:P,Q=-P,-Q
            yield P,Q

def nonunit_pairs(H,primes):
    radius=0
    while 9*(radius+1)**6<=64*H*H:radius+=1
    eligible={i for i in range(1,radius+1) if inert_ok(factor(i,primes))}
    for n,m in combinations(sorted(eligible),2):
        if m-n not in eligible:continue
        P=-3*m*n*(m-n)
        Q=3*m*m*n-m**3-n**3
        if P+Q<0:P,Q=-P,-Q
        if max(abs(P),abs(Q))>H or not normalized(P,Q):continue
        assert P*P+P*Q+Q*Q==(m*m-m*n+n*n)**3
        yield P,Q

def test(P,Q,places,primes,counts,unit):
    for R in places:
        counts[len(R)]+=1
        if unit:
            # Two independent characters vanish at all noncubic prime divisors of P-Q outside three.
            D=[q for q,e in factor(abs(P-Q),primes) if e%3 and q!=3]
            basis=[tuple(log(q,p) for p in R) for q in D]
            chars=[a for a in product(range(3),repeat=len(R)) if all(not dot(a,row) for row in basis)]
            if len(chars)<9:continue
            counts['two']+=1
            if not all(inert_ok(factor(abs(z),primes)) for z in (P,Q)):continue
            counts['inert']+=1
        rows=[tuple(log(q,p) for p in R) for z in [P,Q] for q,e in factor(abs(z),primes) if q!=3]
        alphas=[(1,)+a for a in product((1,2),repeat=len(R)-1) if all(not dot((1,)+a,row) for row in rows)]
        if not alphas:continue
        counts['PQ']+=1
        for z in [P-Q,P+Q]:
            local=[tuple(log(q,p) for p in R) for q,e in factor(abs(z),primes) if e%3 and q!=3 and q not in R and (z==P-Q or q!=2)]
            alphas=[a for a in alphas if all(not dot(a,row) for row in local)]
            if not alphas:break
            counts['minus' if z==P-Q else 'plus']+=1
        if alphas:yield max(abs(P),abs(Q)),P,Q,R,alphas

def run(H,j,unit):
    primes=prime_table(max(50000,isqrt(2*H)+1))
    counts=Counter(); survivors=[]
    pairs=set(unit_pairs(H,j,primes)) if unit else nonunit_pairs(H,primes)
    for P,Q in pairs:
        counts['enumerated']+=1
        if not unit and not inert_ok(factor(abs(Q),primes)):continue
        if not unit:counts['inert']+=1
        possible=[p for p,e in factor(P+Q,primes) if e%3 and shape(p,j)]
        places=(R for i in range(2 if unit else 1,len(possible)+1) for R in combinations(possible,i))
        survivors.extend(test(P,Q,places,primes,counts,unit))
    print('H',H,'j',j,'unit',unit,'counts',counts,'survivors',len(survivors),flush=True)
    print(sorted(survivors)[:10],flush=True)
    return survivors

if __name__=='__main__':
    for unit in [True,False]:
        if run(10**12,5,unit):raise AssertionError("surviving pair")
