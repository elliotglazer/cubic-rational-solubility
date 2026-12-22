"""Exact checks for crossed-unit.md, using integer arithmetic in h, zeta."""
from pathlib import Path
from itertools import product
zero=(0,)*6
def plus(*vv):return tuple(sum(v) for v in zip(*vv))
def scal(k,a):return tuple(k*x for x in a)
def prod(a,b):
    c=[0]*6
    for i,j in product(range(6),repeat=2):
        t=i%3+j%3
        z=i//3+j//3
        x=a[i]*b[j]*2**(t//3)
        if z==2:
            c[t%3]-=x
            c[t%3+3]-=x
        else:c[t%3+3*z]+=x
    return tuple(c)
def cube(x):return prod(x,prod(x,x))
one,h,z=[tuple(int(i==j) for i in range(6)) for j in (0,1,3)]
lam=plus(z,scal(-1,prod(z,z)))
num=plus(one,prod(prod(z,z),plus(prod(h,h),scal(-1,h))))
assert plus(prod(plus(h,scal(-1,one)),cube(lam)),prod(plus(prod(z,h),scal(-1,one)),cube(num)))==zero
print('central cube identity verified')
for p,r in [(9,7),(7,1),(97,45)]:
    j=63*pow(967,-1,p)%p
    s=-(9+r)*(1+j*r)*pow(2*(1-j*r),-1,p)%p
    print('modulus, j, s',p,j,s)
    assert (r*r-85)%p==0 and s=={9:1,7:2,97:5}[p]
from math import isqrt
Y=47
c=8*pow(r+1,-1,p)%p
assert (Y*Y-(1-s**3)**2-4*s**3*pow(c,-3,p))%p==0
src=Path('ordering_split.py').read_text()
exec(compile('x='+src.split('\nx=',1)[1],'ordering_split.py at 97','exec'))
assert F==(1,-12,84,-173,8148,-112908,912673) and l==53

for num,den,expected in [(21,1163,4),(21,484,7)]:
    values=[]
    for p,r in [(9,7),(7,1),(97,45)]:
        j=num*pow(den,-1,p)%p
        s=-(9+r)*(1+j*r)*pow(2*(1-j*r),-1,p)%p
        values.append(s)
    assert values==[expected,2,5]
    print('j=',num,'/',den,'s mod 9,7,97',values)
