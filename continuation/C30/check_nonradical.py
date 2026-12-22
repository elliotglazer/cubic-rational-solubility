"""Elementary residue and discriminant checks for C30/nonradical.md.
Tate and special-fibre hypotheses are separate from these tests."""
from math import isqrt
def prime(p):
    return p>=2 and all(p%k for k in range(2,isqrt(p)+1))
def norm(x,y):
    return x*x-x*y+y*y
n=0
for a in range(-350,351):
    for b in range(-350,351):
        if (a-1)%3 or b%3:continue
        p=norm(a,b)
        if p>80000 or p%3!=1 or not prime(p):continue
        assert (b%9==0)==(pow(3,(p-1)//3,p)==1)
        n+=1
m=0
for x in range(1,73):
    if 72%x:continue
    y=72//x
    if x%2 or y%2:continue
    for a in range(4):
      for b in range(4):
       for c in range(4):
        for d in range(4):
          u,v=norm(a,b),norm(c,d)
          if u%2 and v%2:
            assert (x*u+y*v)%4==2
            m+=1
print(n,'normalized split Frobenius comparisons and',m,'dyadic gluing obstructions checked.')
