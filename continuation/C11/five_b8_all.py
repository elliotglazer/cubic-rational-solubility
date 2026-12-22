from five_b8_local import *
from five_bpencil import transZ1
def columns(A):
    return [trim(list(v)) for v in zip(*(a+[0]*(17-len(a)) for a in A))]
def divide_constant(a,k,p):
    H=([0]*6 if k=='A' else [0]*10)+[1]
    if k=='A':
        for _ in range(6):H=mul(H,[-1,0,1],p)
    b,r=div(a,H,p);assert not r
    assert len(b)<=31
    return b
def enum(A,k,p):
    C=columns(A)
    small=[]
    for a,b,c in params(p):
        D=divide_constant(compose(C,k,p,a,b,c),k,p)
        o=len(odd(D,p))-1
        if o<=10:small.append((a,b,c,o))
    print(k,p,len(small),small[:8],flush=True)
    return small
def cases():
    return [fjZ(),Rmat(K(1)),Rmat(K(0,1))]
def test0():
    Ws=cases()
    for p in (31,37,43):
        for k,W in zip('ABC',Ws):
            A=fromK(W,p);enum(A,k,p)
        localA(p)
        localB(p)
if __name__=='__main__':test0()
