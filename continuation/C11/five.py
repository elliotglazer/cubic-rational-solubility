"""Integral degree-five profiles for the connected unramified case."""
from collections import Counter,defaultdict
from itertools import product
from math import isqrt
from constant import dot6

D=5

def profiles():
    for e in range(2):
        for v in range((D-3*e)//2+1):
            h=D-3*e-2*v
            for j in range(7):
                for i in range(13-2*j):
                    k=i+2*j+D-e
                    beta=i-j+D-e-v
                    if not 0<=beta<=D:continue
                    deg_t=2*(j+e+v)
                    assert k==i+h+deg_t
                    if deg_t not in range(2,15,2):continue
                    kk=2*(i+2*j)+D-e
                    for w in range(3):
                        for q in range(6-2*w):
                            inf=(q,w,w)
                            for a in range(beta+1):
                                b=beta-a
                                gp=2*a+b;gm=a+2*b
                                corr6=6*(3*e*e+4*e*v+2*v*v)+4*(a*gp+b*gm)+3*(q*q+2*w*w)
                                vals=tuple(2*(3*i+3*D-(2*gm if n<3 else 3*e+3*v+gp))-3*inf[n%3] for n in range(9))
                                bars=tuple(2*(3*i+3*D-(2*gp if n<3 else 3*e+3*v+gm))-3*inf[n%3] for n in range(9))
                                assert all((x+y)%6==0 for x,y in zip(vals,bars))
                                bound=6*(2*D*i+D*D+kk)-corr6
                                if bound>=0:
                                    yield (k,e,h,v,i,j,q,w,a,b),vals,bars,bound

def short(l):
    a,b,c,d=l
    for i in range(-3,4):
        for j in range(-3,4):
            if (i-j)%3: continue
            if abs(a+i+j)+2*abs(b+i+j)+abs(c-i)+abs(c-j)+abs(d-i)+abs(d-j)+abs(i)+abs(j)<=3:
                return True
    if a==b and c==d==0:return True # pullback multiple of R_0
    return False
def candidates():
    pp=list(profiles())
    limit=max(p[-1] for p in pp)
    bounds=tuple(isqrt(limit*num//den) for num,den in ((4,27),(4,27),(1,12),(1,18)))
    print('Degree-five profiles and search bounds',len(pp),limit,bounds)
    dic=defaultdict(list)
    for l in product(*(range(-b,b+1) for b in bounds)):
        if l<=tuple(-n for n in l):continue
        dot,height=dot6(l)
        if height<=limit and not short(l):
            dic[tuple(z%6 for z in dot)].append((l,dot,height))
    for p,vals,bars,bound in pp:
        for l,dot,height in dic[tuple(z%6 for z in vals)]:
            if height>bound:continue
            if any(x<d or y<-d for x,y,d in zip(vals,bars,dot)):continue
            assert (bound-height)%12==0
            yield p,l,(bound-height)//12
def summary(rows,which):
    data=defaultdict(list)
    for p,l,n in rows:
        k,e,h,v,i,j,q,w,a,b=p
        if which=='split' and k not in (4,5,11,12,13,14):continue
        if which=='additive' and k not in (4,5,6,10,11,12,13,14,15):continue
        if which=='additive' and e and v==0:continue
        data[k].append((p,l,n))
    print('Case',which)
    print('k   combinations  profiles  vectors  genus excess range')
    for k,v in sorted(data.items()):
        print(k,len(v),len({p for p,l,n in v}),len({l for p,l,n in v}),min(n for p,l,n in v),max(n for p,l,n in v))
    tot=[x for v in data.values() for x in v]
    print('Total',len(tot),len({p for p,l,n in tot}),len({l for p,l,n in tot}))
    return data
if __name__=='__main__':
    res=list(candidates())
    for which in ('all','split','additive'):
        data=summary(res,which)

def rtuple(l):
    a,b,c,d=l
    return (a,b,b,c,d,0,c,0,d)
def coeffs(p,l):
    k,e,h,v,i,j,q,w,a,b=p
    r=rtuple(l)
    absolute=sum(map(abs,r))
    m=5-absolute
    H=sum(map(abs,r[3:6]))-v-e
    rp=sum(max(-c,0) for c in r[:3])+sum(max(c,0) for c in r[6:9])
    rm=sum(max(c,0) for c in r[:3])+sum(max(-c,0) for c in r[6:9])
    s=rp-a;t=rm-b
    if (s-t)%9:return
    pp=(2*s+t)//3; mm=(2*t+s)//3
    assert i+m+H+pp+mm==j
    assert (q-sum(map(abs,r[0:9:3])))%2==0
    assert (w-sum(map(abs,r[1:9:3])))%2==0
    return i,j,m,H,pp,mm

def signed_data(p,l):
    i,j,m,H,pp,mm=coeffs(p,l)
    k,e,h,v,ii,jj,q,w,a,b=p
    r=rtuple(l)
    ix=[q,w,w]
    ins=[(sum(map(abs,r[z:9:3]))-ix[z])//2 for z in range(3)]
    dot,_=dot6(l)
    gp=2*a+b;gm=a+2*b
    out=[]
    for nn in range(9):
        for sign in (1,-1):
            gpm,gmm,xp,xm=(gp,gm,pp,mm) if sign==1 else (gm,gp,mm,pp)
            rr=nn//3
            m6=2*(3*i+15-(2*gmm if rr==0 else 3*e+3*v+gpm))-3*ix[nn%3]-sign*dot[nn]
            assert m6>=0 and m6%6==0
            d=m6//6
            vm=(2*xm if rr==0 else xp+H)
            mult=max(sign*r[nn],0)
            opp=max(-sign*r[nn],0)
            sdisc=sum(max(-sign*r[mm],0) for mm in range(9) if nn//3!=mm//3 and nn%3!=mm%3)
            assert d==vm+i+m+ins[nn%3]-3*mult+2*opp+sdisc, (p,l,nn,sign,d,vm,i,m,ins,mult,opp,sdisc)
            out.append(d)
    return tuple(out)
