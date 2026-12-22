from math import gcd,isqrt
D=229
def pf(d):
    d=abs(d)
    k=2
    while k*k<=d:
        if d%k==0:
            j=0
            while d%k==0:d//=k;j+=1
            yield k,j
        k+=1
    if d>1:yield d,1
def centered(p,r):
    b=(r-9)*pow(r+9,-1,p)%p
    if not b or b==1:return False
    def mul(x,y):return (x[0]*y[0]-x[1]*y[1])%p,(x[1]*y[0]+x[0]*y[1]-x[1]*y[1])%p
    def power(x,k):
        y=1,0
        while k:
            if k%2:y=mul(x,y)
            x=mul(x,x);k//=2
        return y
    # triple with x/y = b^3? x(y-1)/[y(x-1)]→ x/y; yes.
    x=(b,1+b)
    # zeta²(zeta²-b) = zeta - zeta² b = b + (1+b) zeta
    if p%3==2:
        return power(x,(p*p-1)//3)==(1,0)
    w=next(pow(j,(p-1)//3,p) for j in range(2,p) if pow(j,(p-1)//3,p)!=1)
    return pow((b+(1+b)*w)*pow(1-b,-1,p),(p-1)//3,p)==1
def root(p,n):
    y=next(i for i in range(p) if (i*i-D)%p==0)
    for j in range(2,n+1):
        y=next(i for i in range(y,p**j,p**(j-1)) if (i*i-D)%p**j==0)
    return y
def check(m,n):
    d=m*m-D*n*n
    if d%3 or d%9==0 or d%37==0:return
    # s0=(15+r)/2
    r=root(3,2)
    if (m+n*r)%3:r=-r
    sv=(15+r)*pow(2,-1,9)*(m+n*r)*pow(m-n*r,-1,9)%9
    c=6*pow(r+9,-1,9)%9
    sg=1 if sv==(-c)%9 else -1
    r37=9
    if pow(sg*(15+r37)*pow(2,-1,37)*(m+n*r37)*pow(m-n*r37,-1,37),3,37)==36:return
    places=[]
    for p,v in pf(d):
        if p in (2,3,D):continue
        if p==37:return
        t=-m*pow(n,-1,p)%p
        assert (t*t-D)%p==0
        if not centered(p,t):return
        places.append((p,t,v,p%3))
    print(m,n,sg,r,places)
if __name__=='__main__':
    for n in range(1,6):
        for m in range(-65,66):
            if gcd(m,n)==1:check(m,n)
