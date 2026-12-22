"""Verify the threshold example and rerun the exact Frobenius certificate there."""
from fractions import Fraction as Q
from math import isqrt
from pathlib import Path

def prime(p):
    return p>=2 and all(p%q for q in range(2,isqrt(p)+1))

a,b,d=5354,81020,171
assert b*b-229*a*a==-4*d*d and a%3
assert Q(a+171,b-15*171)==Q(5,71)
assert Q(b+15*171,229*(a-171))==Q(5,71)
X=Q(a,d)
R=229*X**3-3*X+Q(4*(229+243),24**3)
assert R==Q(882377*637280443,2**4*3**6*19**3)
assert prime(882377) and prime(637280443)
assert pow(229,(882377-1)//2,882377)==882376 and 637280443%3==1
print('Y²/(s³√229)',R,'support checked')
s37=(b+9*a)*pow(2*d,-1,37)%37
assert s37==29 and (1+s37**3)%37
print('s,1+s³ mod 37',s37,(1+s37**3)%37)
p,r,Y=193,6,70
s=(b+a*r)*pow(2*d,-1,p)%p
j=5*pow(71,-1,p)%p
assert (s,j)==(113,49)
src=Path(__file__).with_name('ordering_split.py').read_text()
old='p,r,j,Y=43,10,1,6'
assert src.count(old)==1
code=src.replace(old,f'p,r,j,Y={p},{r},{j},{Y}')
env={}
exec(compile(code,'ordering_split.py at 193','exec'),env)
assert env['F']==(1,18,-126,-5087,-24318,670482,7189057)
assert env['l']==53
