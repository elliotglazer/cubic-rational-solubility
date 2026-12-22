from five_e import *
from five_bpencil import transZ1
from five_pen import det,matrix
def branchA(M,p):
    d=[]
    for t in range(17):d.append(discr(choose(M,[1,t-1],p),p))
    g=[]
    for a in d:g=gcd(g,a,p)
    print('g',extract(g,p))
    R=[div(a,g,p)[0] for a in d]
    m=max(map(len,R))
    return [interp(range(17),x,p) for x in zip(*(a+[0]*(m-len(a)) for a in R))]
def pj(A,p,chart,order=0):
    n=len(A)-1;j=(n-10)//2-1-order
    d=(2*n-1-2*j)*16
    def make(t):
        a=[val(g,t,p) for g in A]
        if chart!=None:a=[z%p for z in transZ1(a,chart)]
        return det(matrix(a,j),p)
    X=range(d+1)
    q=interp(X,list(map(make,X)),p)
    print('chart',chart,'degree',len(q)-1,'infty',d+1-len(q),'orders',extract(q,p)[0])
    return q
def gcdB(A,p):
    G=[]
    for chart in (None,2,3):
        m=pj(A,p,chart)
        G=gcd(G,m,p);print('gcd',len(G)-1,'orders',extract(G,p)[0])
        if len(extract(G,p)[1])<80:print('rem',extract(G,p)[1])
        if len(extract(G,p)[1])==1:break
    return G
def cases():
    rows=[((7,0,3,1,0,1,1,1,1,2,1),(1,1,-1,0),8),((7,0,3,1,0,1,1,0,1,2,1),(1,1,0,-1),8)]
    for frame in bsample(rows,24):
        pr,l,n,(p,z),B,x,y=frame
        print(l,B)
        A=branchA(polys(frame),p);print('n',len(A)-1)
        G=gcdB(A,p)
if __name__=='__main__':cases()
def matpoly(A,p,alpha):
    n=16
    B=[(transZ1(a+[0]*(n+1-len(a)),alpha)[::-1] if alpha!=None else [0]*(n+1-len(a))+a[::-1]) for a in A]
    return [trim([h%p for h in r]) for r in zip(*B)]
def orders(A,p,alpha,c):
    B=matpoly(A,p,alpha)
    m=len(A)
    G=[]
    for a in B:
        a+=[0]*(m-len(a))
        H=(transZ1(a,c)[::-1] if c!=None else a[::-1])
        G.append([h%p for h in H])
    return [next((j for j,h in enumerate(a) if h),17) for a in zip(*G)]
def clusters(A,p):
    for alpha in [0,None,2]:
        print('alpha',alpha)
        B=matpoly(A,p,alpha)[0]
        print('rem',len(B)-1,extract(B,p)[1])
        for c in [0,1,-1,None]:
            v=orders(A,p,alpha,c)
            if v[0]:
                print(c,v[:v.index(0)+1])
