"""Exhaustive ternary verification of the split six-label refinement."""
from itertools import product, combinations
from collections import Counter
count=Counter()
for beta,a,b,d in product(range(3),repeat=4):
    c=beta-a-b; k=-beta+a-d; f=beta+b+d
    U=b-k;V=d-c;W=b+k-c-d
    assert (W-beta-a-(a+d-b))%3==0
    assert (U-f+a)%3==(V-beta-a-f)%3==0
    count['rows']+=1
    for h,alpha in product(range(3),repeat=2):
        labels=(h-alpha,-h,h,h,-h,h+alpha)
        for p,q,r,s in product(range(3),repeat=4):
            u=p-q+r-s;v=p-q-r+s;w=p+q-r-s
            linear=(p-s)*c+(q-r)*d-(p-r)*b-(q-s)*k
            quadratic=-h*((p-s)**2+(q-r)**2+(p-r)**2+(q-s)**2)
            bracket=sum(L*(i-j)**2 for L,(i,j) in zip(labels,combinations((p,q,r,s),2)))
            assert (linear-u*V-v*U-w*W)%3==0
            assert (quadratic-h*(u*u+v*v-w*w))%3==0
            assert (bracket-h*u*u+alpha*u*v)%3==0
            count['shifts']+=1
print(count)
