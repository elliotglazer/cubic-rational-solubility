from itertools import product
from collections import Counter
def scan(L):
 W=L.W;zero=L.zero;F=L.F;vec=L.vec;U=L.U
 add=L.add;neg=L.neg;sub=L.sub;lin=L.lin
 Ts={c:set() for c in vec}
 for t,xs in W.items():
    for x in xs:Ts[x].add(t)
 cs=[c for c in vec if W[c]!=W[neg(c)]]
 sums={c:{add(a,b) for a in W[c] for b in W[neg(c)]} for c in cs}
 print('k',Counter(len(W[c]&W[neg(c)]) for c in cs))
 for j,r in product(F,F):
    w=(0,0,1,r,0,0);u=(2,j,0,0,0,0)
    ans=[]
    for c in cs:
        kk=len(W[c]&W[neg(c)])
        for g in W[c]&W[neg(c)]:
            q=next((i for i in F if g==lin(i,c)),None)
            if q!=None and sub(w,lin(q,U)) not in sums[c]:continue
            for t in Ts[c]:
                M=add(t,u);M0=add(M,U)
                if g in W[M0] and add(g,c) in W[add(M,w)] and sub(g,c) in W[sub(M,w)]:ans.append((kk,q,c,g,t,M0))
    print('case',j,r,len(ans),Counter((k,i) for k,i,*_ in ans))
    if ans:
        print('first', min(ans,key=lambda x:x[1]==None))
if __name__=='__main__':
 import local9,localram
 for L in (local9,localram):scan(L)
