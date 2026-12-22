from math import gcd,isqrt
from class_numbers import discr

def primes(H):
    sieve=bytearray(H+1)
    for p in range(2,H+1):
        if not sieve[p]:
            yield p
            for j in range(p*p,H+1,p):sieve[j]=1

def data(a,b):
    N=b**3-3*a**3
    c=4 if (a,b)==(-513,325) else 1
    pole=N//c**3
    assert all(pole%p for p in primes(isqrt(pole)))
    h=b**3-2*N
    assert N==pole*c**3
    def form(x,y):return pole*(x**3-3*c*c*x*y*y)+h*y**3
    return pole,c,h,form

def lexkey(p,x,y):
    # finite root eta=-x/y mod p
    return (p,-x*pow(y,-1,p)%p)

def virtual(A,B,H=600,L=850):
    pole,c,h,form=data(A,B)
    D=discr(A,B)
    table={}
    for p in primes(L):
        if p==pole or p==3:continue
        roots=[i for i in range(p) if not form(i,1)%p]
        if roots:table[p]=roots
    bad=abs(D//3)*6*B//gcd(B,1)
    nrows=0;full=0
    piv={}
    for y in range(1,H+1):
        # indexes i correspond to x=i-H
        N=[abs(form(x,y)) for x in range(-H,H+1)]
        for p,roots in table.items():
            if not y%p:continue
            for r in roots:
                for i in range((H+r*y)%p,len(N),p):
                    while not N[i]%p:N[i]//=p
        for j in range((H+y*c)%3,len(N),3):
            while not N[j]%3:N[j]//=3
        for i,n in enumerate(N):
            x=i-H
            if n>L*L or gcd(x,y)!=1: continue
            v=abs(form(x,y))
            if gcd(v,bad//3)!=1 or not v%9:continue
            nrows+=1;full+=n==1
            row={(pole,0):2}
            depth=(y*c*pow(x-y*c,-1,3)%3) if (x-y*c)%3 else 0
            if v%3==0:
                row[(3,0)]=1;v//=3
            if n>1:
                v//=n
                row[lexkey(n,x,y)]=1
            for p in table:
                if v==1:break
                if v%p==0:
                    e=0
                    while not v%p:e+=1;v//=p
                    if e%3:row[lexkey(p,x,y)]=e%3
            assert v==1,(x,y,v,n)
            # no factor of pole since y<pole
            coef={(x,y):1}
            added=False
            while row:
                t=max(row)
                if t not in piv:
                    piv[t]=(row,depth,coef)
                    added=True
                    break
                p0,d0,c0=piv[t]
                f=-row[t]*p0[t]%3
                for src,dst in [(p0,row),(c0,coef)]:
                    for key,r in src.items():
                        a=(dst.get(key,0)+f*r)%3
                        if a:dst[key]=a
                        elif key in dst:del dst[key]
                depth=(depth+f*d0)%3
            if not added and depth:
                print('success',A,B,y,nrows,full,len(coef),depth)
                return coef
    print('no relation',A,B,nrows,full,len(piv))
if __name__=='__main__':
    import sys,json
    H=int(sys.argv[1]);L=int(sys.argv[2])
    for a,b in [(-72,163),(-513,325),(-57,64),(-192,73)]:
        r=virtual(a,b,H,L)
        if r:
            json.dump([[x,y,t] for (x,y),t in r.items()],open('unit%d.json'%abs(a),'w'))
