"""Degree-six, six geometric branches. Profiles for full vertical tests."""
from itertools import product
from collections import defaultdict,Counter
from math import isqrt
def gram6(i,j):
    return 13 if i==j else -2 if i//3==j//3 else 1 if i%3==j%3 else 4
def row(l):
    a,b,c,d=l
    return (a,b,b,c,d,0,c,0,d)
def pairing(l):
    x=row(l)
    y=tuple(sum(t*gram6(i,j) for i,t in enumerate(x)) for j in range(9))
    return y,sum(t*z for t,z in zip(x,y))

def profiles():
    for e in range(3):
        for v in range((6-3*e)//2+1):
            h=6-3*e-2*v
            if e==1 and h<1:continue
            for j in range(7):
                for beta in range(3,6):
                    i=j+e+v+beta-6
                    if i<0 or i+2*j>15:continue
                    for q in range(7):
                        for w in range((6-q)//2+1):
                            inf=(q,w,w)
                            for theta in (1,2):
                                for a in range(beta-2):
                                    A=theta+a;B=beta-A
                                    gp=2*A+B;gm=A+2*B
                                    ell=2*(i+2*j)+6-e
                                    corr6=6*(3*e*e+4*e*v+2*v*v)+4*(A*gp+B*gm)+3*(q*q+2*w*w)
                                    lim=6*(12*i+36+ell)-corr6-12
                                    if lim<0:continue
                                    vals=tuple(2*(3*i+18-(2*gm if n<3 else 3*e+3*v+gp))-3*inf[n%3] for n in range(9))
                                    bars=tuple(2*(3*i+18-(2*gp if n<3 else 3*e+3*v+gm))-3*inf[n%3] for n in range(9))
                                    yield (e,h,v,i,j,q,w,A,B,theta),vals,bars,lim
def short(l):
    a,b,c,d=l
    return any(abs(a+i+j)+2*abs(b+i+j)+abs(c-i)+abs(c-j)+abs(d-i)+abs(d-j)+abs(i)+abs(j)<=2 for i in (-1,0,1) for j in (-1,0,1) if (i-j)%3==0)
def norm_sign(l):
    # permute cyclically the signed rows' three paired columns if fixing row zero?
    return l
def candidates():
    pp=list(profiles())
    limit=max(p[-1] for p in pp)
    bounds=tuple(isqrt(limit*num//den) for num,den in ((4,27),(4,27),(1,12),(1,18)))
    print('profiles and search bounds',len(pp),limit,bounds)
    dic=defaultdict(list)
    for l in product(*(range(-b,b+1) for b in bounds)):
        if l<=tuple(-n for n in l):continue
        dot,height=pairing(l)
        if height<=limit and not short(l):
            dic[tuple(z%6 for z in dot)].append((l,dot,height))
    for p,vals,bars,bound in pp:
        e,h,v,i,j,q,w,A,B,theta=p
        for l,dot,height in dic[tuple(z%6 for z in vals)]:
            if height>bound:continue
            if any(x<d or y<-d for x,y,d in zip(vals,bars,dot)):continue
            l1,l2,l3,l4=l
            if (l1+2*l2-l3-l4+A-B-3*theta)%9:continue
            assert (bound-height)%12==0
            yield l,p,(bound-height)//12
def coeffs(l,p):
    e,h,v,i,j,q,w,A,B,theta=p
    l1,l2,l3,l4=l
    n0=abs(l1)+2*abs(l2);n1=abs(l3)+abs(l4)
    lt=n0+n1-A-B;df=-l1-2*l2+l3+l4-A+B
    u=(3*lt+df)//6;y=(3*lt-df)//6
    assert u+y==lt and 3*(u-y)==df and (y-u-theta)%3==0
    return n0,n1,u,y
def group(cs):
    groups=defaultdict(list)
    for l,p,g in cs:
        e,h,v,i,j,q,w,A,B,theta=p
        n0,n1,u,y=coeffs(l,p)
        groups[(l,u,y)].append((p,g))
    return groups
def brief(cs):
    print('profiles',len(cs),'classes',len(set(l for l,p,g in cs)),'groups',len(group(cs)))
    print('max p0', max(sum(map(abs,row(l))) for l,p,g in cs))
    print('k',Counter(p[3]+2*p[4]+6-p[0] for l,p,g in cs))
    print('j',Counter(p[4] for l,p,g in cs))
    print('i',Counter(p[3] for l,p,g in cs))
    print('p0',Counter(sum(map(abs,row(l))) for l,u,y in group(cs)))
    print('u-y',Counter(u-y for l,u,y in group(cs)))
if __name__=='__main__':brief(list(candidates()))
def restrictions(l,p):
    e,h,v,i,j,q,w,A,B,theta=p
    n0,n1,u,y=coeffs(l,p)
    dot,_=pairing(l)
    gp,gm=2*A+B,A+2*B
    out=[(0,i),(0,j),(0,j)]
    for n in range(9):
        for sign in (1,-1):
            gpm,gmm=(gp,gm) if sign==1 else (gm,gp)
            z=2*(3*i+18-(2*gmm if n<3 else 3*e+3*v+gpm))-3*(q,w,w)[n%3]-sign*dot[n]
            assert z>=0 and z%6==0
            d=i if n<3 else j
            out.append((d-z//6,d))
    for f in (0,1):
        for t in range((6+n0+2*n1-9*f)//2+1):
            L=max(t+3*f-n0-n1-(e+v)-j,-n0-j,-n0-j+(t-n1-v+2)//3)
            U=A+B+n1-6*f-t
            out.append((-U,-L))
    return out
def write_in(cs,f='signed6.in'):
    with open(f,'w') as fi:
        for idx,((l,u,y),ls) in enumerate(sorted(group(cs).items())):
            print(idx,*l,u,y,len(ls),file=fi)
            for p,gn in ls:
                print(*p,gn,*(a for t in restrictions(l,p) for a in t),file=fi)
if __name__=='__main__':write_in(list(candidates()))
