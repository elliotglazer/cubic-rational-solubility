"""Section and hyperelliptic residual cases in degree twelve."""
from twelve import wt,best
from nine import cases
from nine_w import rep
from constant import dot6
from collections import Counter
from itertools import product
from functools import cache

@cache
def shorts(l):
    r=[]
    for z in (-1,0,1):
        R=rep(l,z);m=wt(R)
        assert wt(best(R))==m
        if m<=4:r.append((z,R))
    return r
def reverse(k):return (-k)%3
def counts(R):
    m=wt(R)
    arms=[m%2,0,0]
    inf=[0,0,0]
    sig=[[m%2,0,0] for _ in range(2)]
    marked=[m%2,0,0]
    for c,a in enumerate(R):
        if not a:continue
        t=1 if a>0 else -1
        n=abs(a)
        if c==9:
            A,P,M=1,1,2
            marked[t]+=n
        else:
            A,P,M=((0,2,2),(1,0,1),(2,1,0))[c//3]
            inf[c%3]+=n
        arms[t*A]+=n
        sig[0][t*P]+=n
        sig[1][t*M]+=n
    return arms,inf,sig,marked
def square6(data):
    (e,h,v,i,j,beta),inf,(a,b,E,F),l=data
    A=a+2*E+F;B=b+E+2*F
    gp=2*A+B;gm=A+2*B
    corr6=6*(3*e*e+12*e*v+18*v*v)+4*(A*gp+B*gm+6*(E*E+E*F+F*F))+3*sum(u*u for u in inf)
    height=dot6(tuple(3*y for y in l))[1]
    return 6*(72*i+144)-corr6-height
def check(data,z,R):
    (e,h,v,i,j,beta),inf,(a,b,E,F),l=data
    arms,w,sig,marked=counts(R)
    if E or F:return
    prof=(12-beta,a,b)
    cut=0
    for r,counts0 in enumerate(sig):
        dif=tuple(t-3*u for t,u in zip(prof,counts0))
        if dif==(0,0,0):continue
        if cut or dif[0]<=0:return
        if dif==(dif[0],-2*dif[0],dif[0]):side=1
        elif dif==(dif[0],dif[0],-2*dif[0]):side=2
        else:return
        cut=dif[0]
        if cut%3:return
        arm=side if r==0 else reverse(side)
        level=r
    if not cut:return
    c=[x-y for x,y in zip(arms,(h,v,v))]
    if min(c)<0:return
    for t,j0 in enumerate((i,j,j)):
        if c[t]+(cut if t==arm else 0)-3*marked[t]!=3*j0:return
    vv=[3*x-y for x,y in zip(w,inf)]
    if min(vv)<0 or any(x%2 for x in vv):return
    return (tuple(c),tuple(x//2 for x in vv),(level,arm,cut),square6(data)//6)
if __name__=='__main__':
    seen=set()
    wins=Counter()
    for data in cases(4):
        l=data[3]
        for z,R in shorts(l):
            if wt(R)<=2:
                if (l,z) not in seen:
                    print('low',l,z,R)
                    seen.add((l,z))
                continue
            t=check(data,z,R)
            if t:
                assert data[0]==(3,1,0,0,1,6)
                assert l in [(0,1,0,-1),(2,1,-1,-1),(0,1,-1,0)]
                rp,rm=rep(l,1),rep(l,-1)
                assert rp[0]*rm[0]==1
                r0=rep(l,0)
                assert wt(r0)==4 and counts(r0)[0][0]==2 and counts(r0)[3][0]==0
                wins[t[-1]]+=1
                print('sections',data,z,R,t)
    assert wins==Counter({27:6,45:2})
    assert seen=={(l,0) for l in [(0,0,0,0),(1,0,0,0),(0,1,0,0),(0,0,1,0),(0,0,0,1),(2,2,-1,-1),(2,0,0,0)]}
    print('sections by square',wins)
