from five_disc import *
from itertools import product
from collections import Counter
def tH(p):return [(-9)%p,0,0,1]
def oddset(q,p):return odd(q,p)
def totalodd(a,b,p):
    if not a or not b:return -1
    return len(a)+len(b)-len(gcd(a,b,p))-1+(len(a)%2==0 or len(b)%2==0)
def b0test(L,p):
    H=tH(p); B=add(L,H,p)
    A=add(L,[-6%p],p)
    C=add([0,0,0]+mul(L,mul(A,A,p),p),scale(H,4,p),p)
    D0=mul(L,B,p);D1=mul([0,1],mul(L,C,p),p);D2=mul([0,1],mul(B,C,p),p)
    a=odd(D0,p);b=odd(D1,p);c=odd(D2,p)
    cnt=[len(q)-1 for q in (a,b,c)]
    if min(cnt)<0:return max(cnt)<=4
    return totalodd(a,b,p)<=4
def b0enum(p):
    ok=[]
    for x in product(range(p),repeat=4):
        L=trim(list(x))
        if b0test(L,p):ok.append(tuple(v if v<=p//2 else v-p for v in L))
    print(p,len(ok),ok[:45],flush=True)
if __name__=='__main__':
    for p in (5,7,11,13):b0enum(p)
def sumP(p,*args):
    t=[]
    for w in args:t=add(t,w,p)
    return t
def prodP(p,*args):
    t=[1]
    for w in args:t=mul(t,w,p)
    return t
def ds(L,alpha,p):
    H=tH(p)
    return sumP(p,mul(H,H,p),scale(mul(L,L,p),-12,p),scale(mul(H,L,p),-12*alpha,p))
def norm_x(L,a,p):
    # z=H/R satisfies J z²+B z+C and Phi=t³(z³+12z²+36z)-4H.
    J=(3*a*a+1)%p
    H=tH(p);T=[0,0,0,1]
    B=add(scale(L,6*a,p),scale(H,-1,p),p)
    C=scale(mul(L,L,p),3,p)
    # J²Phi = uz+v
    U=mul(T,sumP(p,mul(B,B,p),scale(C,-J,p),scale(B,-12*J,p),[36*J*J%p]),p)
    V=add(prodP(p,T,C,add(B,[-12*J%p],p)),scale(H,-4*J*J,p),p)
    return sumP(p,prodP(p,C,U,U),scale(prodP(p,B,U,V),-1,p),scale(mul(V,V,p),J,p))
def od(q,p):
    d=len(odd(q,p))-1
    return d+(d%2) if d>=0 else d
def test_x(p):
    xs=Counter();ok=[]
    for x in product(range(p),repeat=4):
        L=trim(list(x))
        for a in range(p):
            if not (3*a*a+1)%p:continue
            d=od(ds(L,a,p),p)
            if d>4:continue
            n=od(norm_x(L,a,p),p)
            if n>4 or d>2 and n>0:continue
            xs[(d,n)]+=1
            ok.append((a,tuple(z if z<=p//2 else z-p for z in L),d,n))
    print(p,len(ok),xs,ok[:8])
    return ok
