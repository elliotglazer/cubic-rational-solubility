from subprocess import check_call
from five_b7 import exact7
from five_pen_exact import check_table
from verify_brank import main as early
from five_e import main as late
from five_branch import branch_candidates,rtuple
from math import isqrt
p=1000000009;z=115381398
assert p%3==1 and all(p%d for d in range(2,isqrt(p)+1))
assert (z*z+z+1)%p==0 and all(pow(i,6,p)!=1 for i in range(2,26))
for pr,l,n in branch_candidates():
    assert max(map(abs,rtuple(l)))<10 and 5+sum(map(abs,rtuple(l)))<54
for src in ('five_signed','five_poly','five_ab'):
    check_call(['clang++','-std=c++17','-O3',src+'.cpp','-o',src])
early()
check_table()
rest=late()
exact7()
from five_b8_exact import all8
all8(rest)
print('checked branch profiles through k=8')
