from five_disc import *
P=1000000009
PEN=[
 [[], [-2,-2,4,4,-2,-2],[-1,-2,0,2,1],[4,11,10,3],[-4,0,-5],[0,4]],
 [[2,0,-6,0,6,0,-2],[],[-1,0,2,0,-1],[0,-13,0,-5],[4,0,3],[0,-4]],
 [[],[2,-2,-4,4,2,-2],[-1,2,0,-2,1],[-4,11,-10,3],[-4,0,-5],[0,4]]]
def det(a,p):
    n=len(a);r=1
    a=[t[:] for t in a]
    for i in range(n):
        k=next((k for k in range(i,n) if a[k][i]),None)
        if k==None:return 0
        if i!=k:a[k],a[i]=a[i],a[k];r=-r
        h=a[i][i];r=r*h%p;g=pow(h,-1,p)
        for j in range(i+1,n):
            t=a[j][i]*g%p
            if t:
                for k in range(i+1,n):a[j][k]=(a[j][k]-t*a[i][k])%p
    return r%p

def matrix(a,j):
    n=len(a)-1
    b=[i*c for i,c in enumerate(a)][1:]
    return [([0]*i+f[::-1]+[0]*(k-j-1-i))[:2*n-1-2*j] for f,k in [(a,n-1),(b,n)] for i in range(k-j)]
def fj(p):
    J=[[],[],[]]
    for t in range(17):
        d=discr(choose(PEN,[1,t],p),p)
        h=[1]
        for i in range(6):h=mul(h,[-1,0,1],p)
        a,r=div(d,h,p)
        assert not r
        J[0].append(a+[0]*(17-len(a)))
    return [interp(range(17),y,p) for y in zip(*J[0])]
def main(p=P):
    A=fj(p);print('A',[(len(x)-1,extract(x,p)[0]) for x in A]);A=[div(a,[0,1],p)[0] if a and a[0]==0 else a for a in A] if False else A
    common=[]
    for j in (2,1,0):
        X=range((31-2*j)*16+1)
        Y=[det(matrix([val(z,t,p) for z in A],j),p) for t in X]
        w=interp(X,Y,p)
        common=gcd(common,w,p)
        print(j,'deg',len(w)-1,'orders',extract(w,p)[0], 'gcd',len(common)-1,extract(common,p)[0], 'rem',len(extract(common,p)[1])-1)
    print('extra',extract(common,p)[1])
if __name__=='__main__':main()
def trans(A,t,p):
    out=[]
    for i in range(17):
        b=[]
        for j in range(i,17):b=add(b,scale(A[j],t**(j-i)*comb(j,i),p),p)
        out.append(b)
    return out[::-1]
def pencil_common(p=P):
    A=fj(p)
    common=[]
    for c in [None,2,3,4,5]:
        B=trans(A,c,p) if c else A
        for j in [2]:
            X=range((31-2*j)*16+1)
            Y=[det(matrix([val(z,t,p) for z in B],j),p) for t in X]
            w=interp(X,Y,p)
            common=gcd(common,w,p)
            print(c,j,'deg',len(w)-1,'orders',extract(w,p)[0], 'gcd',len(common)-1,extract(common,p)[0], 'rem',len(extract(common,p)[1])-1)
