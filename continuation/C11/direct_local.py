from direct import *
@lru_cache(None)
def universalDisc(idx):
    key,g=list(groups().items())[idx]
    N,D,W,w,den,m,M=prep(key,g)
    return discM(M)
def orderAt(h,s):
    return next((i for i,a in enumerate(transZ1(h,s)[::-1]) if a),10000)
def ords(R,s):
    return [orderAt(h,s) for h in R]
def initial(R,s,k,p=7):
    O=ords(R,s)
    r=min(o+j*k for j,o in enumerate(O))
    T=[transZ1(h,s)[::-1][o] if o+j*k==r else K() for j,(h,o) in enumerate(zip(R,O))]
    e=min(val7(c) for h in R for c in h)
    U=trim([modQ(x//(K(2,-1)**e),7) for x in T])
    d=len(odd(U,p))-1
    return r,U,d+d%2
def quick(idx):
    R=universalDisc(idx)
    key,g=list(groups().items())[idx];u,v,*_=info(key,g)
    print('case',idx,key,'k',v-u,flush=True)
    for s in [1,-1]:
        print('s',s,ords(R,s))
        for a in (0,3 if idx in [19,28] else 4):
            r,U,d=initial(R,s,s*(v-u-a))
            print('ord eta',-s*a,'base',r,'odd',d,'T',U,'target',val(U,(2*s)**(s*(a-v+u)) if s*(a-v+u)>=0 else pow(2*s,s*(a-v+u),7),7) if a==0 else None,flush=True)
if __name__=='__main__':
    for j in [8,32,19,28,13,29,38]:quick(j)
