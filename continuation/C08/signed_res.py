from signed_pure import *
def resultant(A,B):
    n,m=degree(A),degree(B)
    if not m:return prod(*([B[0]]*n))
    r=0
    while len(A)>=len(B):
        C=[[]]*(len(A)-len(B))+B
        A=trim([sub(mul(u,B[-1]),mul(v,A[-1])) for u,v in zip(A,C)])
        r+=1
    A,h=prim(A)
    f=scale(resultant(B,A),(-1)**(m*n))
    a=n-r*m-degree(A)
    den=B[-1]
    for i in range(m):
        f=mul(f,h)
        while a<0:
            v=gcd(f,den)
            if len(v)<2:break
            f=quo(f,v);den=quo(den,v)
            if len(den)==1:
                f=scale(f,pow(den[0],-1,p))
                den=B[-1];a+=1
    assert den==B[-1]
    if len(den)==1:return scale(f,pow(den[0],a,p))
    assert a>=0
    return prod(f,*([den]*a))
def main(i):
    A=disc(i)
    A,content=prim(A)
    bad=prod([0,1],[1,12],[1,3])
    assert len(A[-1])==1 and len(quo(radical(content),gcd(radical(content),bad)))==1
    R=monic(resultant(A,dz(A)))
    print('res',i,degree(A),degree(R),flush=True)
    for a in range(p):
        count=0
        while True:
            q,r=div(R,[(-a)%p,1])
            if r:break
            R=q
            count+=1
        if not count:continue
        f=[(-a)%p,1]
        if degree(gcd(bad,f)):
            print('bad',a,count)
            continue
        D=test(A,f)
        assert len(D)==1
        print('normal',a,count,'gcd',D[0][1])
    for j in range(5):
        print('gcd step',j,'degree',degree(R))
        if j==3:print("residual",R,"test",test(A,R))
        R=gcd(R,dep(R))
if __name__=='__main__':
    for i in (14,39):main(i)
