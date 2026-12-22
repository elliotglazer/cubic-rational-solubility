"""Finite linear checks of C23/packet.md over F3, including isotropic V."""
from itertools import product
from random import Random
rng=Random(3117)

def rank(rows):
    basis={}
    for row in rows:
        row=[a%3 for a in row]
        for i,w in basis.items():
            if row[i]:
                row=[(x-row[i]*y)%3 for x,y in zip(row,w)]
        i=next((i for i,x in enumerate(row) if x),-1)
        if i>=0:
            basis[i]=[(x*row[i])%3 for x in row]
    return len(basis)

def defect(n,h,z,a,w):
    # C:X'→F3^z, p:X'→F3^w, φD first a coordinates; X first h rows.
    C=[[rng.randrange(3) for _ in range(z)] for _ in range(n)]
    p=[[rng.randrange(3) for _ in range(w)] for _ in range(n)]
    def predicted(l):
        rbar=rank([row[a:] for row in C[:l]])
        total=rank([row+d for row,d in zip(C[:l],p[:l])])
        return rbar+min(a,total-rbar)
    best=(predicted(h),predicted(n))
    for M in product(range(3),repeat=a*w):
        delta=[[sum(x*y for x,y in zip(d,M[j*w:(j+1)*w]))-r[j]
                 for j in range(a)]+r[a:] for r,d in zip(C,p)]
        actual=(rank(delta[:h]),rank(delta))
        assert all(k<=m for k,m in zip(actual,best))
        if actual==best:
            return 1
    raise ValueError((C,p,best))

def metric(g,c,alpha,beta,sf,su,delta,m,a,b,df,du):
    # change in coefficient λ in Hermitian test minus short scalar pairing.
    # Scalar terms af, a' cancel separately. U correction sees V first = 0.
    rf,rv=alpha*g,beta*c
    coeff=-delta*m+sf*g*(-df*g-rf*m)+su*c*(-du*c-rv*m)
    expected=-delta*m-sf*(df+alpha*m)-su*(du+beta*m)
    assert (coeff-expected)%3==0

if __name__=="__main__":
    count=0
    for n,z,w in product(range(1,6),range(4),range(3)):
        for h,a in product(range(n+1),range(z+1)):
            for _ in range(3):
                count+=defect(n,h,z,a,w)
    print("Joint ranks verified",count)
    count=0
    for g,c in product((1,2),repeat=2):
        for t in product(range(3),repeat=8):
            metric(g,c,*t[:6],0,0,*t[6:])
            count+=1
    print("Fourth-letter coefficients verified",count)
