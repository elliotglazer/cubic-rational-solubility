from itertools import product
from collections import Counter
def norm(a,b): return a*a-a*b+b*b
dirs=Counter()
for a,b,c,d in product(range(-3,4),repeat=4):
    N=norm(a,b)+norm(c,d)
    H=3*(N-a*d+b*c)
    if H==3:
        assert N<=2
        dirs[(a+b)%3,(c+d)%3]+=1
assert len(dirs)==8 and all(count==3 for count in dirs.values()) and (0,0) not in dirs
def det(a,b,c):return sum(a[i]*(b[i-2]*c[i-1]-b[i-1]*c[i-2]) for i in range(3))%p
hits=Counter()
for p in [7,13,19,31,37,43,61,67,73,79,97,103,109,127,139]:
    def div(a,b):return a*pow(b,-1,p)%p
    z=next(x for x in range(2,p) if (x*x+x+1)%p==0)
    powers=[1,z,z*z%p]
    for U,V in product(range(1,p),repeat=2):
        u,c=pow(U,3,p),pow(V,3,p)
        r,m=U,V
        D=((-3*r*r*m+2*r-m)*(r*r*m-2*r)-(r*r-2*r*m+3)*(2*r*m-1))%p
        assert D==(-3*(r*r-1)*(r*m-1)**2)%p
        hits['eliminant']+=1
        if r*r%p!=1 and m!=r and m*r%p!=1:
            a=(m+div(1,m))%p
            C=div(a*r*r-2*r,r*r-1)
            assert div(m*C-1,m-C)==(-m*div(r*m-1,r-m)**2)%p
            hits['inverse ratio']+=1
        if u==c or u*c%p==1 or u*u%p==1 or c*c%p==1:continue
        f=lambda t:(t+pow(t,-1,p))%p
        A=[f(U*t) for t in powers];B=[f(V*t) for t in powers]
        num=(A[0]-B[0])*(A[1]-B[1])
        den=(A[0]-B[1])*(A[1]-B[0])
        x=div(num,den)
        cube=div(U-V,U*V*(1-div(z*z,U*V)))
        assert x==div(u*c-1,u-c)*pow(cube,3,p)%p
        hits['cross ratio']+=1
        for j in range(3):
            for sig in (1,-1):
                P=[]
                for i in range(3):
                    a,b=A[i],B[(j+sig*i)%3]
                    P.append((1,-a-b,a*b))
                V0=pow(V*powers[j],sig,p)
                assert (det(*P)==0)==(((U+V0)*((U*V0)**3-1))%p==0)
                hits['collinearity']+=1
print('norm-three vectors by residue',sorted(dirs.items()))
print(hits)
