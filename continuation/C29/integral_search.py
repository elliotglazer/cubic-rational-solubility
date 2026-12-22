"""Exhaustive bounded arithmetic tests for integral.md, excluding degenerate parameters."""
from math import gcd,isqrt
from collections import defaultdict
from sys import argv
from time import perf_counter
from integral import cube,prime


def search(bound):
    stamp = perf_counter()
    primes = [p for p in range(2, 2*bound+2) if prime(p)]

    def factor(n,table):
        n = abs(n)
        for q in primes:
            if q*q>n:
                break
            if n%q==0:
                k = 0
                while n%q==0:
                    k += 1
                    n //= q
                table[q] = table.get(q,0)+k
        if n!=1:
            table[n] = table.get(n,0)+1

    def divisors(table,cutoff):
        lo = [1]
        for q,e in table.items():
            prev = tuple(lo)
            for i in range(1,e+1):
                power = q**i
                for x in prev:
                    if power*x<=cutoff:
                        lo.append(power*x)
        return lo

    # R is invariant under s -> 1/s, u -> 1/u.
    # Primitive pairs strictly ordered up to s inversion, u parametrized by a,b positive.
    by_key = defaultdict(list)
    num_s = 0
    for m0 in range(2,bound+1):
        for n in range(1,m0):
            if gcd(m0,n)!=1:
                continue
            for m in (-m0,m0):
                P,Q = m**3+n**3,m**3-n**3
                factors = {}
                factor(m+n,factors)
                factor(m*m-m*n+n*n,factors)
                key = 1
                for q,e in factors.items():
                    key *= q**((e-int(q==2))%3)
                assert P%key==0
                by_key[key].append((P,Q,m,n))
                num_s += 1
    maxkey = max(by_key)
    print('H',bound,'s values',num_s,'keys',len(by_key),'index seconds',round(perf_counter()-stamp,3),flush=True)
    num_u=filtered=candidates=hits=0
    for a in range(1,bound+1):
        for b in range(1,bound+1):
            if a==b or a==3*b or gcd(a,b)!=1:
                continue
            U,V = a*(a-3*b)*(a+3*b), 3*b*(a*a-b*b)
            num_u += 1
            factors = {}
            for v in (a,a-3*b,a+3*b):
                factor(v,factors)
            for key in divisors(factors,maxkey):
                for P,Q,m,n in by_key.get(key,()):
                    filtered += 1
                    g = gcd(P,U)
                    p,c = P//g,U//g
                    if not (cube(p) or (p%2==0 and cube(p//2))):
                        continue
                    candidates += 1
                    if cube(p*(c*c*Q*Q+3*V*V*p*p)):
                        hits += 1
                        print('cube',a,b,m,n,flush=True)
    print('u values',num_u,'pairs',num_s*num_u,'divisor matches',filtered,'reduced matches',
          candidates,'cubes',hits,'total seconds',round(perf_counter()-stamp,3),flush=True)
    return hits,num_s*num_u


if __name__=='__main__':
    for arg in argv[1:]:
        search(int(arg))
