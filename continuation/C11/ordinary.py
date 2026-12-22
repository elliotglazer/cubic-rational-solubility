from pure2 import *
from itertools import product
def irreds():
    for n in range(1,4):
        for r in product(range(13),repeat=n):
            g=list(r)+[1]
            if n==1:
                if r[0] in (0,1,2,11,12):continue
            elif any(val(g,x,13)==0 for x in range(13)):continue
            yield g
def ordinary_bound(A):
    R=[modK(q,13) for q in A]
    counts=Counter();failed=[]
    for g in irreds():
        def times(x,y):
            return div(mul(x,y,13),g,13)[1]
        def inv(x):
            h=[1];e=13**(len(g)-1)-2
            while e:
                if e%2:h=times(h,x)
                x=times(x,x);e//=2
            return h
        V=trim([div(r,g,13)[1] for r in R])
        assert V
        d=len(V)-1;U=trim([scale(u,i,13) for i,u in enumerate(V)][1:])
        while U:
            y=inv(U[-1]);assert times(y,U[-1])==[1]
            while len(V)>=len(U):
                t=times(scale(V[-1],-1,13),y)
                for j,w in enumerate(reversed(U)):
                    V[-1-j]=add(V[-1-j],times(w,t),13)
                assert not V[-1];trim(V)
            V,U=U,V
        q=d-2*(len(V)-1)+d%2
        counts[(len(g)-1,q)]+=1
        if q<6:failed.append(g)
    print('ordinary lower bounds',sorted(counts.items()),'fail',failed[:12],flush=True)
    return counts,failed
if __name__=='__main__':
    for i in (14,39):ordinary_bound(eta(i)[0])
