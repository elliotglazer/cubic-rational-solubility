"""Small exact F3 audit of C12 quadratic trace and character."""
from itertools import product
from random import Random

e=(1,0,0)
r=(0,1,0)
I=((1,0,0),(0,1,0),(0,0,1))


def col(*cs):
    return tuple(tuple(x%3 for x in row) for row in zip(*cs))


def scale(c,x):
    return tuple(c*y%3 for y in x)


def plus(*rows):
    return tuple(sum(v)%3 for v in zip(*rows))


def add(*ms):
    return tuple(plus(*rows) for rows in zip(*ms))


def smul(c,M):
    return tuple(scale(c,row) for row in M)


def apply(M,v):
    return tuple(sum(x*y for x,y in zip(row,v))%3 for row in M)


def multiply(M,N):
    return col(*(apply(M,z) for z in zip(*N)))


def beta(v,w):
    return (v[0]*w[0]-v[1]*w[1]+v[2]*w[2])%3


def B(b,g,u,v,h):
    return ((0,b,-g),(-b,u,h),(-g,-h,v))


def main():
    rng=Random(13)
    vec=lambda: tuple(rng.randrange(3) for _ in range(3))
    mat=lambda: tuple(vec() for _ in range(3))
    count=0
    for ub,vb,hb,ug,vg,hg in product(range(3),repeat=6):
        A=B(1,0,ub,vb,hb)
        C=B(0,1,ug,vg,hg)
        for w in [(0,1,0),(0,0,1),(0,1,1),(0,1,2)]:
            aw,cw=apply(A,w),apply(C,w)
            L=col(w,scale(-1,aw),scale(-1,cw))
            selfadj=all((L[i][j]*[1,-1,1][i]-L[j][i]*[1,-1,1][j])%3==0
                        for i,j in product(range(3),repeat=2))
            assert selfadj==((aw[2]+cw[1])%3==0)
            if not selfadj:
                continue
            randD=lambda: add(*(smul(a,M) for a,M in zip(vec(),(I,A,C))))
            D,E,H=randD(),mat(),randD()
            def theta(D,E):
                return (beta(apply(E,e),w)-2*beta(apply(D,e),apply(D,w)))%3
            assert apply(L,apply(D,e))==apply(D,w)
            assert theta(add(D,H),add(E,matH:=mat(),multiply(D,H)))==(theta(D,E)+theta(H,matH))%3
            def F(D,Z,X):
                return beta(plus(scale(2,apply(D,X)),Z),apply(L,X))
            x=vec()[:2]+(0,)
            y=vec()[:2]+(0,)
            zg,zh=vec(),vec()
            assert (F(H,zh,y)-F(add(D,H),plus(zg,zh,apply(D,x)),y)
                    +F(D,zg,plus(x,y))-F(D,zg,x))%3==0
            for s in (1,2):
                Ds=smul(s,I)
                Es=smul(2*s*s,I)
                assert theta(add(D,Ds),add(E,smul(s,D),Es))==theta(D,E)
                residual=(F(Ds,apply(Es,e),apply(D,e))
                          -F(D,apply(E,e),apply(Ds,e)))%3
                assert residual==(-s*theta(D,E))%3
                count+=1
    print("Verified",count,"second-digit and residue tests.")


if __name__=="__main__":
    main()
