"""Enumerate signed lower blocks on a 3-dimensional rotation complement."""
from itertools import product, combinations

def plus(*vs):
    return tuple(sum(z)%3 for z in zip(*vs))

def mul(k,v):
    return tuple(k*x%3 for x in v)

def matprod(M,v):
    return tuple(sum(x*y for x,y in zip(row,v))%3 for row in M)

def transpose(M):
    return list(zip(*M))

def lower(eta,delta):
    s=eta*delta
    free=[(j,i) for j,sign in enumerate((eta,1,delta))
             for i,sign2 in enumerate((-1,-s,-1)) if sign == sign2]
    for vals in product(range(3),repeat=len(free)):
        ld=[[0,0,0] for _ in range(3)]
        for (j,i),x in zip(free,vals):
            ld[j][i]=x
        Bs=[]
        for (u,v,z),b,g in zip(ld,[1,0,0],[0,0,1]):
            Bs.append(((0,b,-g),(-b,u,v),(-g,-v,z)))
        yield Bs,ld

def coeffs(w,Bs):
    A,D,C = [matprod(B,w) for B in Bs]
    ret=[]
    for j,B in enumerate(Bs):
        b,psi,g=(int(j==i) for i in range(3))
        u,v,z=B[1][1],B[1][2],B[2][2]
        R=plus(mul(b,w),mul(-u,A),mul(v,C),matprod(B,A))
        T=plus(mul(-g,w),mul(-v,A),mul(-z,C),matprod(B,C))
        Y=mul(-1,matprod(B,D))
        ret.append((R,T,Y))
    def h(i,j):
        R,T,Y=ret[i]
        return (mul(-1,Y),R,(0,0,0))[j]
    def k(i,j):
        R,T,Y=ret[i]
        return (mul(-1,R),Y,mul(-1,T))[j]
    return [plus(f(i,j),mul(-1,f(j,i))) for f in (h,k)
                for i,j in combinations(range(3),2)],ret

def scan():
    for eta,delta in product([1,-1],repeat=2):
        s=eta*delta
        for x,y in ((1,0),(0,1),(1,1),(1,-1)):
            if x and y and s==-1:
                continue
            w=(0,x,y)
            sign = -eta*(1 if x else s)
            count=partial=full=zero=0
            cases=[]
            for Bs, ld in lower(eta,delta):
                count+=1
                coeff,ret=coeffs(w,Bs)
                if all(not any(v[1:]) for v in coeff):
                    partial+=1
                    cases.append(ld)
                if all(not any(v) for v in coeff):
                    full+=1
                if all(not any(v) for row in ret for v in row):
                    zero+=1
            assert partial == full == zero
            print(eta,delta,w,"sign",sign,"of",count,
                    "Pzero",partial,"zero",full,"L-com",zero)
            if cases:
                print(" examples",cases[:3])

if __name__=="__main__":
    scan()
