from five_poly import *
def resultant(a,b,p):
    h=1
    if not a or not b:return 0
    while len(b)>1:
        r=div(a,b,p)[1]
        if not r:return 0
        if len(a)%2==0 and len(b)%2==0:h=-h
        h=h*pow(b[-1],len(a)-len(r),p)%p
        a,b=b,r
    return h*pow(b[-1],len(a)-1,p)%p

def der(a,p):
    return trim([i*a[i]%p for i in range(1,len(a))])
def disc(a,p):
    if not a or not a[-1]:return 0
    n=len(a)-1
    return (-1)**(n*(n-1)//2)*resultant(a,der(a,p),p)*pow(a[-1],-1,p)%p

def bdisc(a,p):
    if a[-1]:return disc(a,p)
    return a[-2]**2*disc(a[:-1],p)%p
def discr(Q,p):
    d=max(map(len,Q))-1
    if d<0:return []
    S=list(range(8*d+1))
    return interp(S,[bdisc([val(w,s,p) for w in Q],p) for s in S],p)
def sqrfree(a,p):
    if not a:return []
    b=gcd(a,der(a,p),p)
    return div(a,b,p)[0]
def odd(a,p):
    if not a:return []
    if len(a)==1:return a
    da=der(a,p)
    if not da:return odd(a[::p],p)
    g=gcd(a,da,p)
    h=div(a,g,p)[0]
    if len(g)==1:return a
    t=odd(g,p)
    u=gcd(h,t,p)
    return mul(div(h,u,p)[0],div(t,u,p)[0],p)
def extract(a,p):
    w=[]
    for t in (0,1,-1):
        n=0
        while a and not val(a,t,p):a=div(a,[-t,1],p)[0];n+=1
        w.append(n)
    return w,a
def describe(Q,p):
    d=discr(Q,p)
    print('Δ',len(d)-1,'odd',len(odd(d,p))-1,'distinct',len(sqrfree(d,p))-1,'ram',extract(d,p)[0], 'rem',len(extract(d,p)[1])-1, 'sqfree_rem',len(sqrfree(extract(d,p)[1],p))-1)
if __name__=='__main__':
    for frame in sample(examples()):
        pr,l,n,(p,z),B,x,y=frame
        if not B or pr[0]==6 and pr[1] and not pr[3]:continue
        print('profile',pr,l,B)
        M=polys(frame)
        if len(B)==1:describe(M[0],p)
        elif len(B)==2:
            gg=[]
            for t in [0,1,2,3,4,5,-1,-2]:
                Q=choose(M,[1,t],p);print(t,end=' ');describe(Q,p)
                gg=gcd(gg,discr(Q,p),p)
            print('common Δ',len(gg)-1,'ram',extract(gg,p)[0])
