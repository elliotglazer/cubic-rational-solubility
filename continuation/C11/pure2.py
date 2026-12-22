from pure import *
def eta(i):
    key,g=list(groups().items())[i]
    u,v,*_=info(key,g)
    R=universalDisc(i)
    d=v-u
    F=primitiveK(changeR(R,linK(1,d),linK(-1,d)))
    H=primitiveK(changeR(R,mulK(linK(-1,3-d),[K(1),K(3),K(3)]),mulK(linK(1,3-d),[K(-1),K(3),K(-3)])))
    return F,H
def test2():
    for j in (14,29,39):
        A,B=eta(j)
        for k,R in enumerate((A,B)):
            Rt=transR(R,1)
            m=next(i for i,v in enumerate(Rt) if v)
            print('family',j,'type',k,'m',m)
            for p in (7,13):
                f=modK(Rt[m],p);w,b=extract(f,p)
                print('p',p,'order',w,'degree',len(f)-1,'odd',len(odd(f,p))-1)
                for s in (1,-1,0,prime_z(p),-prime_z(p)):
                    if s not in (1,-1):continue
                    z=ords(R,s);b0=min(z)
                    T=trim([modQ(transZ1(v,s)[::-1][b0],p) if j0==b0 else 0 for j0,v in zip(z,R)])
                    e=len(odd(T,p))-1
                    print(s,b0,'m',e+e%2,'incoming',extract(T,p)[0][1],'T',T)
if __name__=='__main__':test2()
