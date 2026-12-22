from points import *
def certfield(a,b,p):
    if p%3!=1 or a*b%p==0:return
    M.p=p
    I=M.I
    u=a*I(b)%p
    if not roots([3-12*u**3,0,1],p):return
    D=roots([3-12*u**3,0,1],p)[0]
    z=(1-D)*I(2)%p
    if not roots([-z,0,0,1],p) or not roots([z-1,0,0,1],p):return
    o=roots([1,1,1],p)[0]
    t=(3+D)*I(3-D)%p
    d=6*u*I(3-D)%p
    w=o*(d-o*o*(t-1))*I(d-o*(t-1))%p
    m=(w+1+I(w))%p
    q0=d*I(t)*roots([-z,0,0,1],p)[0]%p
    q=[q0*o**i%p for i in range(3)]
    pp=[(1-r-I(r))*I(3)%p for r in q]
    fac=(w+1)*I(w*w+w+1)%p
    theta=[(r-w*fac)*I(r-fac)%p for r in pp]
    if len(set(theta))!=3:return
    xsq=[r*w**2%p for r in theta]
    if any(x==0 or x==1 for x in xsq):return
    def sixthroot(x):
        for y in roots([-x,0,1],p):
            q=roots([-y,0,0,1],p)
            if q:return q[0]
        return
    pi=[sixthroot(X) for X in xsq[:2]]
    if not all(pi):return
    pi.append(w*I(pi[0]*pi[1])%p)
    assert [pow(x,6,p) for x in pi]==xsq
    return o,D,q0,pi
def graphs(a,b,p,data):
    M.p=p
    I=M.I
    o,D,q0,P=data
    H=lambda x:(x+I(x))%p
    E=lambda x:(x-I(x))%p
    x=[pow(v,3,p) for v in P]
    h=[H(v) for v in x]
    dlt=(sum(v*v for v in h)-prod(h)-4)%p
    assert dlt
    data={}
    for i in range(3):
        j=(i+1)%3;k=(i+2)%3
        U,V=E(x[i]),E(x[j])
        d=(h[k]-H(x[i]*I(x[j])))%p
        f=(h[k]-H(x[i]*x[j]))%p
        A=P[i]*I(P[j])%p;B=P[i]*P[j]%p
        assert d*f*U*V%p
        def uv(t,kind):
            r=[0,0,0]
            if kind==0:
                r[i]=U*I(d)%p;r[j]=-V*I(d)%p;r[k]=-E(x[i]*I(x[j]))*I(d)%p
                g=A*pow(o,t,p)%p
            else:
                r[i]=U*I(f)%p;r[j]=V*I(f)%p;r[k]=-E(x[i]*x[j])*I(f)%p
                g=B*pow(o,t,p)%p
            return [1]+[((int(a==k)+r[a])*I(g)+(int(a==k)-r[a])*g)*I(2)%p for a in range(3)]
        for aa in range(3):
            for bb in range(3):
                lines=[uv((aa-bb)%3,0),uv((aa+bb)%3,1)]
                assert len(M.RREF(lines)[1])==2
                data[i,aa,bb]=lines
    fails=[]
    for (i,x,y),L in data.items():
        for (j,z,w),K in data.items():
            if (i,x,y)==(j,z,w):continue
            meet=((x!=z and y!=w) if i==j else (y==z if j==(i+1)%3 else x==w))
            rank=len(M.RREF(L+K)[1])
            if rank!=(3 if meet else 4):
                fails.append(((i,x,y),(j,z,w),rank,meet))
    print(a,b,p,o,D,q0,P,'fails',len(fails),fails[:3])
    return not fails
if __name__=='__main__':
    for a,b in [(-57,64),(-24,73),(-72,163),(-192,73)]:
        for p in sift.primes(30000):
            try:
                D=certfield(a,b,p)
                if D and graphs(a,b,p,D):break
            except ValueError:continue
