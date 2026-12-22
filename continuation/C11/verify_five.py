"""Rebuild and run all required degree-five checks from this directory."""
from subprocess import check_call
from math import isqrt
from five_signed import runs
from five_small import allowed,main as small
from five_pen_exact import main as pencil
from five import coeffs,rtuple
from collections import Counter

p=1000000009;z=115381398
assert p%3==1 and all(p%d for d in range(2,isqrt(p)+1))
assert (z*z+z+1)%p==0 and all(pow(i,6,p)!=1 for i in range(2,26))
for src in ('five_signed','five_poly'):
    check_call(['clang++','-std=c++17','-O3',src+'.cpp','-o',src])
data=list(runs(24))
assert len(data)==17882 and all(m==24 for _,_,_,m,_ in data)
assert all(max(map(abs,rtuple(l)))<10 and 5+sum(map(abs,rtuple(l)))<54 for _,l,_,_,_ in data)
rest=[(pr,l,n,len(B)) for pr,l,n,m,B in data if B]
assert len(rest)==5708 and len({l for pr,l,n,h in rest})==161
print('admissible',len(data),'passing section tests',len(rest),'vectors',len({l for pr,l,n,h in rest}))
for which in ('split','additive'):
    keep=[(pr,l,n,h) for pr,l,n,h in rest if allowed(pr,l,which) and pr[0]>=10]
    print(which,'residual after small-k, local and outer tests',len(keep),'vectors',len({l for pr,l,n,h in keep}),'by k',sorted(Counter(pr[0] for pr,l,n,h in keep).items()))
small()
pencil()
print('all finite degree-five checks passed')
