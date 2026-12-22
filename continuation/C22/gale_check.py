"""Small independent check of the Gale product constants over split fields."""
from random import Random
from math import prod
rng = Random(22633)
def trial(p):
    a=rng.sample(range(1,p),6)
    a,b=a[:3],a[3:]
    q=rng.randrange(1,p-1)
    r=[t for t in range(p) if (prod(x-t for x in b)+q*prod(x-t for x in a))%p==0]
    if len(r)!=3:return False
    rng.shuffle(r)
    a,b,r=[{j:seq[j%3] for j in range(-12,12)} for seq in (a,b,r)]
    inv=lambda x:pow(x,-1,p)
    def plane(m,sign):
        # for either sign, use c = d - i + sign*j, where d=-m or m
        M=[]
        for i in range(3):
            for j in range(3):
                c=(m-i+sign*j)%3
                row=[0]*9
                row[i]=b[j]-r[c]
                row[j+3]=r[c]-a[i]
                row[c+6]=a[i]-b[j]
                M.append(row)
        for j in (4,5):
            row=[0]*9;row[j]=1;M.append(row)
        row=[0]*9;row[0]=1;M.append(row)
        for i,row in enumerate(M): row.append(int(i==11))
        for j in range(9):
            i=next(i for i in range(j,len(M)) if M[i][j]%p)
            M[i],M[j]=M[j],M[i]
            M[j]=[x*inv(M[j][j])%p for x in M[j]]
            for i in range(len(M)):
                if i!=j:
                    M[i]=[(x-M[i][j]*y)%p for x,y in zip(M[i],M[j])]
        assert not any(M[i][-1] for i in range(9,len(M)))
        return [M[i][-1] for i in range(6)]
    A={(m,e):plane(m,e) for m in range(3) for e in (1,-1)}
    def z(k,j):
        v=[0]*6;v[k]=1
        v[3+(j+1)%3]=(b[j-1]-a[k])*inv(b[j+1]-b[j-1])%p
        v[3+(j-1)%3]=(a[k]-b[j+1])*inv(b[j+1]-b[j-1])%p
        return v
    def w(j,d,k,e):
        return sum(x*y for x,y in zip(A[(d-e*j)%3,e],z(k,j)))%p
    def phi(j,d,e):
        return (b[j-e]-a[1])*inv(b[j+e]-a[0])*(b[j+e]-r[d+1])*inv(b[j-e]-r[d+1])%p
    def c(j,d):
        return -q*prod(a[i]-r[d-i] for i in range(3))*(b[j+1]-a[0])*(b[j-1]-a[0])*inv((b[j+1]-b[j-1])**2*w(j,d,0,1)*w(j,d,0,-1))%p
    for d in range(3):
        for e in (1,-1):
            for j in range(3):
                assert (w(j,d,0,e)*phi(j,d,e)-w(j,d,1,e))%p==0
            h=(a[1]-b[2])*inv(a[0]-b[2])%p
            assert (w(1,d+e,0,e)*(phi(1,d+e,e)-h)-w(0,d,0,e)*(phi(0,d,e)-h))%p==0
            assert (phi(1,d+e,e)-h)%p
    # non-grid global relation on a sample of points.
    for t in range(4*p):
        x=[rng.randrange(p) for _ in range(3)]
        y=[0,0,rng.randrange(p)]
        y[0]=(-sum((a[i]-b[1])*x[i] for i in range(3))-(b[2]-b[1])*y[2])*inv(b[0]-b[1])%p
        y[1]=(-sum(x)-sum(y))%p
        if (prod(x)-q*prod(y))%p:continue
        P=lambda i,j,c:(a[i]-r[c])*x[i]+(b[j]-r[c])*y[j]
        v=lambda j,d,e:sum(l*m for l,m in zip(x+y,A[(d-e*j)%3,e]))
        values=[]
        for d in range(3):
            for j in range(3):
                assert (prod(P(i,j,d-i) for i in range(3))-c(j,d)*y[j]*v(j,d,1)*v(j,d,-1))%p==0
            values.append(prod(P(i,j,d-i) for i in range(3) for j in range(3))*inv(prod(a[i]-r[d-i] for i in range(3)))%p)
        assert len(set(values))==1
    return True

if __name__=='__main__':
    print(sum(trial(p) for p in (13,19,31,37,43,61) for _ in range(100)))
