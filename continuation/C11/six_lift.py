from six_two import *
def rootfp(N,p):
    # normalized constant 1
    assert N[0]
    A=scale(N,pow(N[0],-1,p),p)
    S=[1]
    for i in range(1,(len(N)-1)//2+1):
        S.append((A[i]-sum(S[j]*S[i-j] for j in range(1,i)))*pow(2,-1,p)%p)
    assert mul(S,S,p)==A
    return S
def sqerror(N,P):
    while len(N)<25:N.append(0)
    assert N[0]
    A=scale(N,pow(N[0],-1,P),P)+[0]*25
    S=[1]
    for i in range(1,13):
        S.append((A[i]-sum(S[j]*S[i-j] for j in range(1,i)))*pow(2,-1,P)%P)
    B=mul(S,S,P)+[0]*25
    return [(A[i]-B[i])%P for i in range(13,25)]
def nparam(xs,p):
    q,c,u=xs
    a=(1-12*q*q)*pow(12*q,-1,p)%p
    L=add(scale(tH(p),q,p),[0,c*u*u%p,-2*c*u%p,c],p)
    N=norm_x(L,a,p)
    return N,L,a
def lift(p,a0,L,jmax=6):
    from five_abcheck import kernel
    q=-L[0]*pow(9,-1,p)%p;c=(L[3]-q)%p
    xs=[q,c,0];N,L,a=nparam(xs,p)
    assert a==a0
    print('p',p,'xs',xs,'square',rootfp(N,p))
    P=p
    for j in range(1,jmax):
        y=sqerror(nparam(xs,P*p)[0],P*p)
        assert all(v%P==0 for v in y)
        rows=[]
        for k in range(3):
            z=xs[:];z[k]+=P
            rows.append([v//P for v in sqerror(nparam(z,P*p)[0],P*p)])
        M=[[(a-b//P)%p for a in r[:-1]]+[b//P] for r in []]
        M=[[(h-z//P)%p for h in g]+[z//P] for g,z in zip(zip(*rows),y)]
        B=kernel(M,4,p)
        print('step',j,'kern',B)
        if len(B)!=1 or not B[0][-1]:break
        xs=[y+x*P for y,x in zip(xs,B[0])]
        P*=p
        print(xs)
    return xs,P
if __name__=='__main__':
    for p,a,L in [(5,2,[1,0,0,4]),(11,1,[3,0,0,9]),(17,8,[12,0,0,8]),(23,1,[18,0,0,15])]:lift(p,a,L)
def Tr(L,a,p):
    T=[0,0,0,1];H=tH(p)
    S=add(H,scale(L,-6*a,p),p);C=scale(mul(L,L,p),3,p);J=(3*a*a+1)%p
    return sumP(p,scale(prodP(p,T,C,C,C),2,p),scale(prodP(p,T,S,C,C),12,p),
       scale(prodP(p,T,C,add(mul(S,S,p),scale(C,-2*J,p),p)),36,p),
       scale(mul(H,add(prodP(p,S,S,S),scale(mul(S,C,p),-3*J,p),p),p),-4,p))
