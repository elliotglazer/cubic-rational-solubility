from six_trace import *
from six_trace_res import run
from five import dot6
Q=1+9*s**2+9*s**4
L=1+3*s-12*s**3+27*s**6-27*s**7
LL=Pol([(-1)**i*x for i,x in enumerate(L.w)])
assert (a**2+4*D**3-W**2).w==[]
assert (w2-48*D**3*Q).w==[]
assert (c+s**3*8*W**3-16*(s-1)**3*L).w==[]
assert (c-s**3*8*W**3+16*(s+1)**3*LL).w==[]
print('Taylor section identities checked')
v=[]
for x in range(-7,8):
 for y in range(-5,6):
  if (x+2*y)%9 or (x+2*y,x)<=(0,0):continue
  dot,H=dot6((x,y,0,0))
  assert H==13*x*x-8*x*y+22*y*y and dot[:3]==(13*x-4*y,11*y-2*x,11*y-2*x)
  if max(abs(z) for z in dot[:3])<=42:
   v.append((x,y))
assert set(v)=={(2,-1),(1,4),(3,3)}
print('signed vectors',v)
for p in [11,17]:
 run(p)
print('all seven degree pairs excluded at 11 and 17')
