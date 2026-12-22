"""Finite linear, cochain and sign tests for C25/moving.md."""
from itertools import product,combinations
def add(x,y):return tuple((a+b)%3 for a,b in zip(x,y))
def mul(k,x):return tuple(k*a%3 for a in x)
def dot(x,y):return sum(a*b for a,b in zip(x,y))%3
def basis(rows):
    out={}
    for u in rows:
        for j,v in out.items():
            if u[j]:u=add(u,mul(-u[j],v))
        if any(u):
            i=next(j for j,a in enumerate(u) if a)
            out[i]=mul(u[i],u)
    return list(out.values())
def axes(n):return [tuple(int(j==i) for j in range(n)) for i in range(n)]
def ker(z):
    if not any(z):return axes(len(z))
    i=next(i for i,c in enumerate(z) if c)
    return [add(x,mul(-dot(x,z)*z[i],axes(len(z))[i])) for j,x in enumerate(axes(len(z))) if i!=j]
def wedge(x,y):
    return tuple((x[i]*y[j]-x[j]*y[i])%3 for i,j in combinations(range(len(x)),2))
def covec(v,g,h):return add(mul(dot(v,g),h),mul(-dot(v,h),g))
def span(z,x,y):return len(basis([x,y,z]))==len(basis([x,y]))
def rank_test():
    n=5
    psi,b,gm,c,tau=axes(n)
    z=(0,)*n
    count=0
    for b0 in (b,z):
        for gamma in [psi,b,add(psi,b),add(psi,mul(-1,b)),gm,z]:
            readings=[]
            for a in (0,1,-1):
                for g,h in combinations(ker(add(b0,mul(a,psi))),2):
                    r=covec(add(psi,mul(a,b0)),g,h)
                    t=mul(-a,covec(gamma,g,h))
                    readings.append(r+t)
            rows=basis(readings)
            ann_r=[z for z in product(range(3),repeat=n) if span(z,b0,psi)]
            ann_t=[z for z in product(range(3),repeat=n)
                   if all(span(gamma,u,(0,)*n) or span(z,gamma,u)
                          for u in (add(b0,psi),add(b0,mul(-1,psi))))]
            assert all(dot(y,r+w)==0 for y in rows for r,w in product(ann_r,ann_t))
            assert 3**(2*n-len(rows))==len(ann_r)*len(ann_t)
            count+=1
    print('projected annihilator cases',count)
    for eps,delta in product((1,-1),repeat=2):
        signs=(1,eps,delta,-eps,-1)
        matrices=[]
        for a in (0,1,-1):
            for g,h in combinations(ker(add(b,mul(a,psi))),2):
                mat=wedge(g,h)
                row=covec(add(psi,mul(a,b)),g,h)+mul(-a,covec(gm,g,h))
                matrices.append(tuple(x if signs[i]==signs[j] else 0
                                     for x,(i,j) in zip(mat,combinations(range(n),2)))+
                                tuple(x if j==1 else 0 for x,j in zip(row,signs))+
                                tuple(x if j==eps*delta else 0 for x,j in zip(row[n:],signs)))
        # Projection costs exactly the three pairings within the rotation space.
        total=len(basis(matrices))
        projection=len(basis([u[-2*n:] for u in matrices]))
        free=sum(signs[i]==signs[j] and j>=3 for i,j in combinations(range(n),2))
        assert total-projection==free
        print('epsilon,delta',eps,delta,'joint rank',total,'projected rank',projection,'free',free)
def cochain_test():
    # d(c(g) g e)(g,h) = - c(g) D(h)e modulo lambda^2.
    count=0
    for x,y,bg,bh,tg,th in product(range(3),repeat=6):
        bg, bh=(bg,tg),(bh,th)
        defect=add(add(mul(x,bg),mul(y,add(bg,bh))),mul(-x-y,add(bg,bh)))
        assert defect==mul(-x,bh)
        count+=1
    print('transported lifts',count)
    # Joint correction for two actual first divisions, plus the mixed one.
    for j,t,s in product(range(3),repeat=3):
        assert (j*(t+s)+j*(t-s)+j*t)%3==0
rank_test()
cochain_test()
