# Finite-field rejection of monomial points on W with upper residual in question.
from itertools import product
def examples(p):
    z=next(i for i in range(2,p) if (i*i+i+1)%p==0); l=(2*z+1)%p
    def cl(x):
        if x%p==0:return None
        a=pow(x%p,(p-1)//3,p);return [1,z,z*z%p].index(a)
    for X in range(1,p):
        if (X**3+1)%p==0 or cl(X*(1+X))!=0:continue
        D=l*(X-1)*pow(X+1,-1,p)%p
        t0=(3+D)%p*pow((3-D)%p or 1,-1,p)%p
        if t0==0 or (3-D)%p==0:continue
        z0=(1-D)*pow(2,-1,p)%p
        q=pow(z0*(1-z0),-1,p)
        P=z0*pow(1-z0,-1,p)%p
        alpha,psi=cl(q),cl(P)
        m=(psi-alpha)%3
        ok=[]
        for R in range(p):
            A=cl(R);B=cl(R+X**3);C=cl(R-1)
            if A==None or B==None or C==None:ok.append(None);continue
            sols=[]
            for i,j in product(range(3),repeat=2):
                if (A-i*m)%3==0 and (A-B-C-m)%3==0 and (B-C-alpha-j*psi)%3==0:
                    sols.append((i,j))
            ok.append(sols)
        yield p,[X,X+1,X+z,X+z*z,t0,2,l,z],ok,m,psi
def test():
    cases=[]
    for p in (97,109,127,151,157,163,181,193,211,223):
        f=list(examples(p))
        cases+=f[:12]
    cases.sort(key=lambda c:(c[3]==0 or c[4]==0))
    es=[]
    # basis X,X+1,X+z,X+z^2,tord,2,l,z
    for a,b,c,d,t in product(range(-5,6),range(-6,7),range(-5,6),range(-3,4,3),range(-3,4,3)):
        if (b+c-a)%3!=0:continue
        e=(a,b,c,d,t)
        if sum(max(v,0) for v in e)>8 or sum(max(-v,0) for v in e)>8:continue
        es += [e+(i,j,k) for i,j,k in product(range(-6,7,3),range(-3,4,3),range(3)) if (k-c)%3==0]
    for p,args,ok,m,psi in cases:
        fac=[{i:pow(x,i,p) for i in range(-6,7)} for x in args]
        left=[]
        for E in es:
            r=1
            for v,e in zip(fac,E):r=r*v[e]%p
            if ok[r]!=[]:left.append(E)
        es=left
    print(len(es))
    for E in es:
        ar=set(product(range(3),repeat=2));k=0
        for p,args,ok,m,psi in cases:
            r=1
            for x,e in zip(args,E):r=r*pow(x,e,p)%p
            if ok[r] is not None:
                ar.intersection_update(ok[r]);k+=1
        if ar and k:print(E,ar)
if __name__=='__main__':test()
