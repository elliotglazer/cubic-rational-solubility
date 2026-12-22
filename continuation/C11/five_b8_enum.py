from five_b8 import *
def params(p):
    for b in range(p):
        for c in range(p):yield 1,b,c
    for c in range(p):yield 0,1,c
    yield 0,0,1
def tform(M,p):
    V=[discr([add(add(g,scale(h,t,p),p),scale(k,t*t,p),p) for g,h,k in zip(*M)],p) for t in range(17)]
    n=max(map(len,V))
    Q=[interp(range(17),w,p) for w in zip(*(a+[0]*(n-len(a)) for a in V))]
    return list(zip(*(f+[0]*(17-len(f)) for f in Q)))
def compose(F,k,p,a,b,c):
    if k=='A':
        g=mul([a,b],[-1,1],p)
        h=mul([-a,c],[1,1],p)
    else:g=[0,a];h=[b,c]
    g,h=trim(g[:]),trim(h[:])
    R=list(F[-1]);G=[1]
    for j in range(15,-1,-1):
        G=mul(G,g,p)
        R=add(mul(R,h,p),mul(list(F[j]),G,p),p)
    return R
def test(p=97,kind='ABC'):
    for k in kind:
        M=form(k,p);F=tform(M,p)
        n=0;C=[];small=[]
        for a,b,c in params(p):
            A=compose(F,k,p,a,b,c)
            if n<5:
                d=discr(project(M,k,a,b,c,p),p)
                assert trim(list(A))==d
            n+=1
            A=trim(A)
            o=len(odd(A,p))-1
            if o<=10:small.append((a,b,c,o))
        print(k,p,n,small[:80],len(small),flush=True)
if __name__=='__main__':test(73)
