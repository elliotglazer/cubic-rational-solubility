"""Check the packed computation by multiplication of ordinary coefficient lists."""
from wild_central import eps_mod9
from central import generator

for p in (307,919,2251,2287,2971,9109):
    H={pow(x,3,p) for x in range(1,p)}
    g=generator(p)
    reps=[0,1,g,g*g%p]
    A=[1]+[0]*(p-1)
    for i in H:
        A=[(a-b)%9 for a,b in zip(A,A[-i:]+A[:-i])]
    assert all(A[x]==A[1] for x in H)
    assert [A[i] for i in reps]==eps_mod9(p,H,reps)
    print(p,"OK")
