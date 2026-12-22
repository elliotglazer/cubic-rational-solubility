"""Check the two explicit number-field certificates in raylift.md, section 4."""
from math import gcd,isqrt
cases=[(-57,64,817723,-752187,2108,6,199,256,1822,1),(-192,73,21622681,-6285424611,9374641,51,29647,5329,4823210,-1)]
for a,b,p,d,u,v,n,r,res,sign in cases:
    assert gcd(a,b)==1 and a%3==0
    assert b**3-3*a**3==p and p%9==1
    assert all(p%t for t in range(2,isqrt(p)+1))
    m=-3*b*(b**3-4*a**3)
    assert d<0 and m==d*isqrt(m//d)**2
    assert d%4==1 and all(d%(t*t) for t in range(2,isqrt(-d)+1))
    assert u*u-d*v*v==4*n**3 and gcd(n,d*v)==1
    assert (r*r-d)%p==0 and res==(u+r*v)*pow(2,-1,p)%p
    assert pow(res,(p-1)//3,p)==1
    assert (-d//3)%3==1 and (u-2*sign)%9==0 and (v-6)%9==0
    print(a,b,'checked')
