from direct_local import *
def powK(g,n):
    a=[K(1)]
    for _ in range(n):a=mulK(a,g)
    return a
def linK(g,n):
    return powK([K(g),K(1)],n)
def changeR(R,a,b):
    return [mulK(v,mulK(powK(a,16-j),powK(b,j))) for j,v in enumerate(R)]
def transR(R,t):
    return [trim(list(x)) for x in zip(*(transZ1(v,t)[::-1] for v in transpose(R)))]
def primitiveK(R):
    z=gcdint(t for row in R for x in row for t in [x.a,x.b])
    return [[x//z for x in row] for row in R]
def pureForms(i):
    key,g=list(groups().items())[i]
    u,v,*_=info(key,g)
    R=universalDisc(i)
    d=v-u
    F=primitiveK(changeR(R,linK(1,d),linK(-1,d)))
    H=primitiveK(changeR(R,mulK(linK(-1,4-d),[K(2),K(1)]),mulK(linK(1,4-d),[K(2),K(-1)])))
    return F,H
def modK(h,p):
    return trim([modQ(q,p) for q in h])
def inspectR(R,p=7):
    RR=transR(R,1);m=next(i for i,h in enumerate(RR) if h)
    for s in [1,-1]:
        z=ords(R,s)
        u=min(z)
        T=trim([modQ(transZ1(h,s)[::-1][u],p) if v==u else 0 for v,h in zip(z,R)])
        d=len(odd(T,p))-1
        print('s',s,'orders',u,'target',d+d%2,'ord',extract(T,p)[0],'shiftords',ords(RR,s)[:6])
    a=modK(RR[m],p);w,b=extract(a,p)
    print('m',m,'deg',len(a)-1,'w',w,'off',len(odd(b,p))-1,'odd',len(odd(a,p))-1)
    if not a:print('mod first',next(j for j,g in enumerate(RR) if modK(g,p)))
def test():
    for j in (14,29,39):
        A,B=pureForms(j)
        for k,U in enumerate((A,B)):
            print('family',j,'type',k)
            for p in (7,13,19):
                print('p',p);inspectR(U,p)
if __name__=='__main__':test()
