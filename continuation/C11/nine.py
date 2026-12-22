"""Enumerate profiles in degree nine. Derivations are in degree9.md."""
from constant import dot6, length
from itertools import product
from collections import Counter
from math import isqrt
def profiles(n):
    for e,j,v in product(range(0,n+1,3),range(5*n//4+1),range(n//2+1)):
        h=n-e-2*v
        if h<0:continue
        for i in range(5*n//2-2*j+1):
            beta=3*(i-j+h+v)+2*e
            if not 0<=beta<=3*n:continue
            for w in range(n//2+1):
                for q in range(n-2*w+1):
                    for E in range(beta//3+1):
                        # e=f by unramified at chain intersection if n<=2; for 3 difference +/-3 possible
                        for F in range(beta//3-E+1):
                            if (E-F)%3:continue
                            for a in range(beta-3*(E+F)+1):
                                b=beta-3*(E+F)-a
                                yield (e,h,v,i,j,beta),(3*q,3*w,3*w),(a,b,E,F)
def lattice(n):
    limit=6*(2*3*n*(3*(5*n//2))+(3*n)**2)
    bounds=tuple(isqrt(limit*num//den) for num,den in ((4,27),(4,27),(1,12),(1,18)))
    for l in product(*(range(-(k//3),k//3+1) for k in bounds)):
        if l<tuple(-y for y in l):continue
        dot,h=dot6(tuple(3*y for y in l))
        if h<=limit:yield l,dot,h
def cases(n):
    lat=list(lattice(n))
    pro=list(profiles(n))
    print('lat',len(lat),'profiles',len(pro))
    d=3*n
    for profile,inf,chain in pro:
        e,h,v,i,j,beta=profile
        a,b,E,F=chain
        A=a+2*E+F;B=b+E+2*F
        gp=2*A+B;gm=A+2*B
        corr6=6*(3*e*e+12*e*v+18*v*v)+4*(A*gp+B*gm+6*(E*E+E*F+F*F))+3*sum(u*u for u in inf)
        vals=[2*(9*i+3*d - (2*gm if k<3 else 3*e+9*v+gp))-3*inf[k%3] for k in range(9)]
        bars=[2*(9*i+3*d - (2*gp if k<3 else 3*e+9*v+gm))-3*inf[k%3] for k in range(9)]
        limit=6*(2*d*3*i+d*d)-corr6
        if limit<0:continue
        for l,dot,height in lat:
            if height>limit:continue
            if any(t<dd or u<-dd or (t-dd)%18 or (u+dd)%18 for t,u,dd in zip(vals,bars,dot)):continue
            yield profile,inf,chain,l
if __name__=='__main__':
    from sys import argv
    n=int(argv[1]) if len(argv)>1 else 3
    res=list(cases(n));vec=set(c[-1] for c in res)
    print('cases',len(res),'vec',len(vec))
    lens={(l,z):length(l,z) for l in vec for z in [-1,0,1]}
    print('lengths',Counter(lens.values()))
    for l in sorted(vec):
        print(l,tuple(lens[l,z] for z in [-1,0,1]))

    if n==3:
        assert (len(res),len(vec))==(847,60)
        print('asymmetric section rows with e=3 and I=0')
        for p,t,c,l in res:
            if p!=(3,0,0,0,1,3) or l[:2]!=(1,1):continue
            square6=6*(81-27-12)-3*sum(y*y for y in t)-dot6(tuple(3*y for y in l))[1]
            assert square6==0
            print(l,t,c,square6)
