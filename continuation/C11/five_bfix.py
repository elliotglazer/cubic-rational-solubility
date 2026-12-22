from five_br1 import *
from functools import lru_cache
@lru_cache(None)
def rep(l):
    out=[]
    for b in [0,1]:
        # b=1 represents pi^*(2R)
        for x,y in product(range(-6,7),repeat=2):
            if (x-y)%3:continue
            r=tuple(c+[x+y-2*b,-x,-y][k1//3] for k1,c in enumerate(rtuple(l)))
            m=5-sum(map(abs,r))-3*b
            if m<0:continue
            out.append((r,b,m))
    return out
def vertical(pr,r,b,m):
    k,e,h,v,i,j,q,w,A,B,theta=pr
    E=h-m-sum(map(abs,r[:3]))-3*b
    H1=sum(map(abs,r[3:6]))-v+E
    H2=sum(map(abs,r[6:9]))-v+E
    assert H1%3==H2%3==0
    def sign(rr):
        xp=sum(max(-c,0) for c in rr[:3])+sum(max(c,0) for c in rr[6:9])+3*b
        xm=sum(max(c,0) for c in rr[:3])+sum(max(-c,0) for c in rr[6:9])
        s=xp-A;t=xm-B
        assert (s-t+3*theta)%9==0
        return (2*s+t)//3,(2*t+s)//3
    ap,bp=sign(r);am,bm=sign(r[:3]+r[6:]+r[3:6])
    n=i+m-2*b
    G=tuple(n+(sum(map(abs,r[t:9:3]))-g)//2 for t,g in enumerate((q,w,w)))
    return (n,*G),(0,H1//3,H2//3),(0,ap,bp),(0,am,bm)
def fixed_rank(pr,l):
    return max([0]+[1+sum(min(v) for v in vertical(pr,*x)) for x in rep(l)])
def trial():
    data=list(run())
    test=Counter()
    for pr,l,n,m,B in data:
        if not B:continue
        r=rank(pr,B)
        h=len(B);f=fixed_rank(pr,l)
        if f>h:print('bad',pr,l,h,f)
        test[r,h-f]+=1
    print('h-f',test)
    for frame in bsample([(p,l,n) for p,l,n,m,B in data if B and rank(p,B)==1 and fixed_rank(p,l)!=len(B)],24):
        pr,l,n,(p,z),B,x,y=frame
        c,o,ss=key(frame)
        if c!='odd':print('survived',pr,l,n,len(B),fixed_rank(pr,l),ss)
if __name__=='__main__':trial()
