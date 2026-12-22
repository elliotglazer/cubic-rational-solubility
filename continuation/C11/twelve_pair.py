from twelve_short import *
def pairs():
    for data in cases(4):
        (e,h,v,i,j,beta),inf,(a,b,E,F),l=data
        r=rep(l,0)
        if wt(r)!=2 or E or F:continue
        arms,w,sig,m=counts(r)
        prof=(12-beta,a,b)
        if any(prof!=tuple(3*(a0+b0) for a0,b0 in zip(t,(0,1,1))) for t in sig):continue
        for rr in (0,1):
            c=tuple(x-y+z for x,y,z in zip(arms,(h,v,v),(2*rr,1-rr,1-rr)))
            if min(c)<0 or c[0]%3:continue
            deg=i-c[0]//3
            if deg<1:continue
            for ww in product(range(3),repeat=3):
                if sum(ww)>2:continue
                # A hyperelliptic pair over the base descends to a single Z, hence must hit the same inserted column, or none.
                if 1 in ww:continue
                extra=tuple(3*(x+z)-y for x,y,z in zip(w,inf,ww))
                if min(extra)<0 or any(x%2 for x in extra):continue
                yield data,rr,deg,ww
if __name__=='__main__':
    st=Counter();wmax={}
    for data,r,b,w in pairs():
        p,inf,chain,l=data
        st[l,r,b]+=1
        assert 1<=b<=4-r and l!=(2,0,0,0)
        if p[0]==3:assert l==(0,1,0,0) and r==1
        if l!=(0,0,1,0):assert inf[1:]==(3,3)
        key=l,r,p[0],b
        if key not in wmax:wmax[key]=[]
        wmax[key].append((inf,w,square6(data)//6))
    print('counts',st)
    for k in sorted(wmax):print(k,wmax[k])
