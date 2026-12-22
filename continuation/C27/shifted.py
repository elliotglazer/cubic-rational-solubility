"""The shifted diagonal pencil over Q3(ζ). Ring O/π⁴, π²=-3."""
from itertools import product
def mul(x,y):
    a,b=x; c,d=y
    return ((a*c-3*b*d)%9,(a*d+b*c)%9)
def add(*x):
    return tuple(sum(t)%9 for t in zip(*x))
def scale(k,x):
    return tuple(k*i%9 for i in x)
zeta=(4,5); pi=(0,1); one=(1,0); zero=(0,0)
for a in [0,1,2]:
    w=[one,zeta,mul(zeta,zeta)][a]
    tau=mul(pi,w); t2=mul(tau,tau)
    allowed=[]
    for d,e in product([-1,0,1],repeat=2):
        s=scale(d,tau)
        if add(mul(w,add(one,s,mul(s,s))),scale(e,mul(tau,add(one,s))))==one:
            allowed.append(('x',d,e))
        s=scale(d,t2)
        if add(scale(e,pi),scale(-1,mul(mul(w,w),add(one,s))),one,s,mul(s,s))==zero:
            allowed.append(('y',d,e))
    print('a=',a,'allowed',allowed)
