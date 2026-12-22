"""Finite search in the true tie formula for linking.md."""
from itertools import product
from check import rank,null,dot
def data(limit):
    for p in range(7,limit,6):
        if any(p%i==0 for i in range(2,int(p**.5)+1)):continue
        zs=[i for i in range(2,p) if (i*i+i+1)%p==0]
        for z in zs:
            z2=z**2%p
            roots={}
            for i in range(1,p):
                roots.setdefault(i**3%p,i)
            def div(x,y):return x*pow(y,-1,p)%p
            def cl(x):return {1:0,z:1,z2:2}[pow(x,(p-1)//3,p)]
            def R(x):return div(1-z*x,1-z2*x)
            for t in range(1,p):
                A,B,C=[(1-t*j)%p for j in (1,z,z2)]
                if not A*B*C or div(B,C) not in roots or (1-t**3)%p not in roots:continue
                X=roots[div(B,C)]
                for v in (1,z,z2):
                    D=v*roots[(1-t**3)%p]%p
                    N=div(z*X*X*D,B)
                    val=(div(R(div(D,B)),R(div(D,A)))*R(X)*R(div(N,X))*R(pow(N,-1,p)))%p
                    short=div(X*X-N,X*X-z*N)*div(N*N-z*X,N*N-X)*R(X)*R(div(N,X))*div(N-z,N-z2)%p
                    assert val==short and (N**3+z*X**3+z2)%p==0
                    if (t-D)%p == 0: continue
                    yield p,z,t,D,list(map(cl,[3,z,t,A,B,C,D,1-D,t+D,t-D,N,X,val]))

def test(limit=500):
    rows=list(data(limit))
    for i in (0,1,2):
        mat=[r for p,z,t,D,r in rows if i==0 or (i==1)==(p%9==1)]
        print(i,len(mat),rank(mat),null(mat,len(mat[0])))
if __name__=='__main__':
    test()
