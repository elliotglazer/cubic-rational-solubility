"""Coefficient and enumerative checks for plane-degree, quartics and septics."""
from functools import lru_cache
from itertools import product
from math import comb


def coeff(n,k):
    return comb(n,k) if 0<=k<=n else 0


@lru_cache(None)
def number(d,double):
    """Göttsche--Pandharipande Thm. 3.6 R(m), ordinary doubles only."""
    if double>(d-1)*(d-2)//2:
        return 0
    if d==1:
        return 1
    # Two ordinary quadratic transformations reduce this class to a conic.
    if (d,double)==(5,6):
        return 1
    r=3*d-2*double
    assert r>=4
    result=0
    for i in range(1,d):
        j=d-i
        for a in range(double+1):
            for b in range(double+1-a):
                e=double-a-b
                # First component has a doubles, b simples. The second
                # has e doubles and the same b simples.
                r1=3*i-2*a-b
                r2=3*j-2*e-b
                if min(r1,r2)<=0:
                    continue
                weight=i*j*coeff(r-4,r1-2)-i*i*coeff(r-4,r1-1)
                result+=(comb(double,a)*comb(double-a,b)*(i*j-b)*weight
                         *number(i,a)*number(j,e))
    return result


def enumerate_degrees():
    low=set()
    count=0
    for a,c in product(range(1,45),repeat=2):
        for b in range(-(3*min(a,c)//2),1):
            D=3*a*c-b*b
            if D>32:
                continue
            for m in (1,4):
                mults=(a-m,c-m,a+c+b-m,a+c+b-m)
                if min(mults)<0:
                    continue
                d=m+sum(mults)
                assert d==3*(a+c-m)+2*b
                assert max(mults)*3<=d
                assert 2*D-3*m*m==d*d-3*sum(x*x for x in mults)
                assert 2*D>=d*m+3*m*m>=4*m*m
                assert m==1 or D==32
                if a<=c and D<=8:
                    low.add((D,a,c,b,d))
                count+=1
    assert low=={(2,1,1,-1,1),(3,1,1,0,3),(3,2,2,-3,3),
                 (5,1,2,-1,4),(6,1,2,0,6),(8,1,3,-1,7),(8,2,2,-2,5)}
    print(count,'reduced signed classes through determinant 96')


if __name__=='__main__':
    enumerate_degrees()
    assert [number(d,0) for d in range(1,8)]==[
        1,1,12,620,87304,26312976,14616808192]
    assert [number(7,n) for n in range(7)]==[
        14616808192,4059366000,1108152240,296849546,
        77866800,19948176,4974460]
    assert number(6,6)==3240
    for d,n in [(4,0),(5,0),(7,6)]:
        assert number(d,n)%3
        print(f'{d=} with {n} double centres:',number(d,n))
