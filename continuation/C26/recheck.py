"""Independent finite checks of all signs, with no shortcut on B."""
from math import gcd,isqrt
from fractions import Fraction as Q
import sift,refine
from functools import lru_cache
@lru_cache(None)
def fac(n):
    assert n>0
    d=2;out={}
    while d*d<=n:
        while not n%d:
            n//=d;out[d]=out.get(d,0)+1
        d+=1 if d==2 else 2
    if n>1:out[n]=1
    return out
def v(n,p):
    s=0
    while n%p==0:s+=1;n//=p
    return s
@lru_cache(None)
def split(p):
    for y in range(1,isqrt(4*p//2187)+1):
        det=4*p-2187*y*y
        if isqrt(det)**2==det:return True
    return False
def direct(h):
    trial=set();passed=set()
    for b in range(1,h+1):
        vb=v(b,3)
        for a in range(-h,h+1):
            if a==0 or gcd(a,b)!=1:continue
            r=v(a,3)-vb
            if r==0 or r==-1:continue
            m=b**3-4*a**3
            n=b**3-3*a**3
            vm=v(m,3)
            if (vm-3*vb)%2 or (m//3**vm-b//3**vb)%3:continue
            if any(p%3==2 and (e-3*fac(b).get(p,0))%2 for p,e in fac(abs(m)).items()):continue
            if any(p%3==2 and (fac(abs(m)).get(p,0)-3*e)%2 for p,e in fac(b).items()):continue
            factors=fac(abs(n))
            if all(e%3==0 for e in factors.values()):continue
            if any(p!=3 and e%3 and (p%3==2 or not split(p)) for p,e in factors.items()):continue
            trial.add((a,b))
            if any(p!=3 and e%3 and p%9 not in (1,8) for p,e in fac(abs(a)).items()):continue
            if r>0 and a//3**r*pow(b,-1,9)%9 not in [1,8]:continue
            passed.add((a,b))
    return trial,passed
if __name__=='__main__':
    H=250
    trial,passed=direct(H)
    assert trial=={ab for ab,n,m in sift.surviving(H,False)}
    assert passed=={ab for ab in trial if refine.extra(ab)}
    for s in trial,passed:
        print('all',len(s),'excluding odd',sum(not(a*b%2) for a,b in s))
    print(sorted(passed))
