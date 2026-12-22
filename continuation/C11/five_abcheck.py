from five_ab import *
def kernel(M,n,p):
    R=[];P=[]
    for row in M:
        a=[c%p for c in row]
        for j,w in zip(P,R):
            if a[j]:a=[(x-a[j]*y)%p for x,y in zip(a,w)]
        i=next((i for i,v in enumerate(a) if v),-1)
        if i<0:continue
        t=pow(a[i],-1,p)
        a=[x*t%p for x in a]
        R.append(a);P.append(i)
    sol=[]
    for i in range(n):
        if i in P:continue
        a=[0]*n;a[i]=1
        for j,w in reversed(list(zip(P,R))):a[j]=-sum(x*y for x,y in zip(a,w))%p
        sol.append(a)
    return sol
def limits(pr,l):
    i,j,m,H,pp,mm=branch_coeffs(pr,l)
    r=rtuple(l);p0=5-m;z=sum(map(abs,r[:3]))
    a=(p0+5)//2;b=(p0-4)//2
    for y,n in enumerate([a,b]):
        for t in range(n+1):
            E=(t-2*z-p0-2*H+pr[1]+2)//3
            L=max(t+3*y-p0,-z-H)
            U=i+5-6*y-t
            yield y,t,L,U,E
def getAB(frame):
    pr,l,n,(p,z),B,x,y=frame
    lim=list(limits(pr,l))
    assert len(y)==len(lim)*len(B)
    out=[]
    for j in range(len(B)):
        top={}
        for ix,(w,t,L,U,E) in enumerate(lim):
            vals=y[j*len(lim)+ix]
            g=interp(x,[(a*pow(u,-L,p))%p for a,u in zip(vals,x)],p)
            for k,v in enumerate(g):
                if v:top[w,t,L+k]=v
        out.append(top)
    return out
def combine(B,b,p):
    return [sum(x*y for x,y in zip(row,b))%p for row in zip(*B)]
def check(frame):
    pr,l,n,(p,z),B,x,y=frame
    lim={(w,t):(L,U,E) for w,t,L,U,E in limits(pr,l)}
    AB=getAB(frame)
    r=rtuple(l);i,j,m,H,pp,mm=branch_coeffs(pr,l)
    gamma=[pr[6],pr[7],pr[7]]
    ncol=[sum(map(abs,r[i:9:3])) for i in range(3)]
    constraints=defaultdict(list)
    col=[[(-pow(z,k,p))**e%p for e in range(32)] for k in range(3)]
    for j0,F in enumerate(AB):
        for (w,t,d),v in F.items():
            L,U,E=lim[w,t]
            if d>U:constraints['H',w,t,d].append((j0,v))
            elif d<E:constraints['E',w,t,d].append((j0,v))
            for q in range(3):
                cap=i+5-5*w-(ncol[q]+gamma[q])//2
                for k in range(min(t+1,d+t-cap)):
                    constraints['G',q,w,d+t,k].append((j0,v*comb(t,k)*col[q][t-k]))
    rows=[];stats=[]
    for label in 'HEG':
        for key,A in constraints.items():
            if key[0]!=label:continue
            h=[0]*len(B)
            for j,v in A:h[j]+=v
            rows.append(h)
        K=kernel(rows,len(B),p)
        stats.append(len(K))
    return [combine(B,b,p) for b in K],stats
def large():
    return [(p,l,n) for p,l,n,m,B in run() if B and rank(p,B)==2 and not (p[1] and not p[2])]
def trial():
    stats=Counter();stats2=Counter()
    for frame in absample(large(),24):
        pr,l,n,(p,z),B,x,y=frame
        W,h=check(frame)
        stats[len(B)-h[0],h[0]-h[1],h[1]-h[2]]+=1
        stats2[(rank(pr,W) if W else 0,len(W))]+=1
        if pr[0]<=7:print(pr,l,len(B),h,W)
    print(stats,stats2)
if __name__=='__main__':trial()
