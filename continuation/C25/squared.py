"""Exact check of the two rational norm conditions of squared.md."""
from math import gcd
from itertools import product
from hesse import norm, add, neg, mul, chart, cubert

def norms(x,y,c):
    u,v,w=(3*y-x,x-y),(-x+c,-y),(-x-c,-y)
    U=add(mul(u,u),neg(mul(v,w)))
    V=add(mul(v,v),neg(mul(w,u)))
    W=add(mul(w,w),neg(mul(u,v)))
    return tuple(map(norm,(u,v,w,U,V,W)))

def check(B):
    n=0
    for x,y,c in product(range(-B,B+1),repeat=3):
        X,Y,H,Z,_,_=chart(x,y,c)
        a,b,d,A,D,E=norms(x,y,c)
        def rows(h):
            return tuple(norm(add(mul((2,0),X),neg(mul(z,h))))
                         for z in ((2,0),(-1,1),(-1,-1)))
        assert rows(H)==(48*d*D,48*b*A,48*a*E)
        assert rows(Z)==(48*d*A,48*b*E,48*a*D)
        n+=1
    print("Distance identities",n)
    for i,k in ((0,0),(-1,1)):
        n=0
        for a,b,d,A,D,E in product(range(3),repeat=6):
            r=(d+D,b+A,a+E)
            s=(d+A,b+E,a+D)
            both=((r[(i+2)%3]-r[(i+1)%3])%3==(s[(k+2)%3]-s[(k+1)%3])%3==0)
            pair=((a+A-b-D)%3==(A+D+E if i==k else a+b+d)%3==0)
            assert both==pair
            n+=1
        print('Class equations',i,k,n)

def find(B):
    mods=[(p,{pow(i,3,p) for i in range(p)}) for p in (7,9,13,19,31,37,43,61)]
    def cube(n):
        return all(n%p in r for p,r in mods) and cubert(n)**3==n
    counts=[0,0]
    samples=[]
    # Projective sign allows y >= 0. Keep both signs of c.
    for y in range(B+1):
        h=3*y*y
        for x in range(-B,B+1):
            g=gcd(x,y)
            a=4*(x*x-3*x*y+h)
            if not a:continue
            for c in range(-B,B+1):
                if gcd(g,c)>1:continue
                b=(x-c)**2+h
                d=(x+c)**2+h
                A=((3*y-x)**2-3*(x-y)**2-x*x+c*c+h)**2+3*(2*(3*y-x)*(x-y)-2*x*y)**2
                D=((x-c)**2-h-(-x-c)*(3*y-x)-3*y*(x-y))**2+3*(2*(x-c)*y+(x+c)*(x-y)+y*(3*y-x))**2
                if not b*d*A*D or not cube(a*A*(b*D)**2):continue
                aa,bb,dd,AA,DD,E=norms(x,y,c)
                assert (a,b,d,A,D)==(aa,bb,dd,AA,DD)
                if not E:continue
                for i,n in enumerate((A*D*E,a*b*d)):
                    if not cube(n):continue
                    counts[i]+=1
                    X,Y,H,Z,_,_=chart(x,y,c)
                    from hesse import cube as fieldcube, bar
                    if not norm(X)*norm(H)*norm(Z)*norm(add(fieldcube(H),fieldcube(Z))):continue
                    if not mul(fieldcube(X),bar(fieldcube(Z)))[1]:continue
                    samples.append((x,y,c,i))
    print('Primitive bound',B,'totals',counts,'nondegenerate',len(samples))
    print(samples[:20])

if __name__=='__main__':
    check(5)
    find(60)
