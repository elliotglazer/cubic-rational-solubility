"""Verify the Picard first-digit matrix and scalar in sample finite fields."""
from itertools import product,combinations

def matrix():
    e=(1,-1,0,0)
    r=(1,1,-1,-1)
    t=(0,0,1,-1)
    bas=[e,r,t]
    for digit in product(range(3),repeat=6):
        u,a,b,c,d,v=digit
        s=a+b+c+d
        h,g,j=a+b-c-d,a-b+c-d,a-b-c+d
        U,V=u-s,u-v
        block=[[0,h,j],[-h,U,g],[j,-g,V]]
        for k,x in enumerate(bas):
            z=[0]*4
            for (i,l),val in zip(combinations(range(4),2),digit):
                z[i]+=val*(x[i]-x[l])
                z[l]-=val*(x[i]-x[l])
            for i in range(4):
                assert (z[i]+(u+s)*x[i]-sum(block[q][k]*bas[q][i] for q in range(3)))%3==0
    print("First-digit matrix passed on all 729 edge-class assignments.")


def scalar(q):
    cnt=0
    roots={i*i%q:i for i in range(q)}
    sqrtm3=roots[(-3)%q]
    for p,r in product(range(1,q),range(q)):
        L=pow(27*p,-1,q)
        d1=(r*r+4*L)%q
        d2=((r-1)**2+4*L)%q
        if not d1 or not d2 or d1 not in roots or d2 not in roots:
            continue
        Up,Um=[(r+i*roots[d1])*pow(2,-1,q)%q for i in [1,-1]]
        Vp,Vm=[(r-1+i*roots[d2])*pow(2,-1,q)%q for i in [1,-1]]
        delta=3*sqrtm3*p*roots[d1]
        assert (delta**2+4*p+27*p*p*r*r)%q==0
        s=(Up-Vp)*(Up-Vm)*(Um-Vp)*(Um-Vm)
        assert (s+L)%q==0
        assert pow((Up-Um)*s*pow(delta*p,-1,q),(q-1)//3,q)==1
        cnt+=1
    return cnt


if __name__=="__main__":
    matrix()
    print("Scalar tests:",sum(scalar(q) for q in (7,13,19,31,37,43,61,73,97,103,127)))
