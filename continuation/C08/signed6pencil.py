import signed_local as a
from collections import Counter
def determinant(M):
    P={0:[1]}
    for row in M:
        Q={}
        for mask,v in P.items():
            for j,b in enumerate(row):
                if not b or mask>>j&1:continue
                n=mask+(1<<j)
                Q[n]=(a.sub if bin(mask>>j).count('1')%2 else a.add)(Q.get(n,[]),a.mul(v,b))
        P=Q
    return P[(1<<len(M))-1]
def disc(F):
    U=[a.scale(F[i],i) for i in range(1,7)]
    b=[a.scale(F[i],6-i) for i in range(6)]
    M=[[[] for j in range(5)] for i in range(5)]
    for i in range(6):
        for j in range(i):
            c=a.sub(a.mul(U[i],b[j]),a.mul(U[j],b[i]))
            for k in range(i-j):
                M[i-1-k][j+k]=a.add(M[i-1-k][j+k],c)
    return determinant(M)
def universal():
    t=[0,0,1]; D=[1,0,-1];s=[0,1];c=[0]*50+[1]
    F=[a.scale(a.pw(t,2),-1),a.scale(a.prod(s,c,t),-2),a.scale(a.prod(t,c,c,D),-1),a.mul(t,[4,0,5]),a.scale(a.prod(s,c,[2,0,7]),2),a.prod(t,c,c,D),a.scale(a.pw(D,2),-4)]
    A=disc(F)
    gcd=a.reduce(a.gcd,A)
    A=[u//gcd for u in A]

    v=[a.trim(A[i:i+50]) for i in range(0,len(A),50)]

    V=v
    assert gcd==5184 and len(V)==19 and max(map(len,V))==41
    assert not any(row for i,row in enumerate(V) if i%3)
    s0=0
    while all(not row or not row[0] for row in V):
        V=[row[1:] for row in V]
        s0+=1
    assert s0==21
    V=[a.quo(row,[1,0,-2,0,1]) for row in V[::3]]
    assert max(map(len,V))==16
    for i,row in enumerate(V):print('R(s,r), coefficient of r^%d'%i,row)
    return V
def discr_resultant(V):
    # determinant of Sylvester matrix of R,R', degree 15
    d=15
    def res(r):
        A=[sum(b[i]*r**j for j,b in enumerate(V) if i<len(b)) for i in range(d+1)]
        B=[i*A[i] for i in range(1,d+1)]
        M=[[0]*i+A+[0]*(d-2-i) for i in range(d-1)]+[[0]*i+B+[0]*(d-1-i) for i in range(d)]
        u=1;sig=1
        for i in range(len(M)-1):
            row=M[i]
            z=row[i]
            if not z:
                m=next((m for m in range(i+1,len(M)) if M[m][i]),None)
                if m is None:return 0
                sig=-sig;M[m],M[i]=M[i],M[m];row=M[i];z=row[i]
            for k in range(i+1,len(M)):
                tar=M[k]
                t=tar[i]
                for j in range(i+1,len(M)):
                    tar[j],rem=divmod(tar[j]*z-t*row[j],u)
                    assert not rem
            u=z
        return sig*M[-1][-1]
    nodes=[];b=[]
    i=0
    while len(nodes)<=6*(2*d-1):
        i+=1
        v=res(i)
        assert v is not None
        nodes.append(i);b.append(v)
    coeff=[]
    for j in range(len(b)):
        coeff.append(b[0])
        assert all((v-u)%(j+1)==0 for u,v in zip(b,b[1:]))
        b=[(v-u)//(j+1) for u,v in zip(b,b[1:])]
    out=[]
    for i in range(len(coeff)-1,-1,-1):
        out=a.add(a.mul(out,[-nodes[i],1]),[coeff[i]])
    out=a.trim(out)
    shift=0
    while out and not out[0]:
        out=out[1:];shift+=1
    assert out
    gcd=a.reduce(a.gcd,out)
    assert shift==28 and len(out)==125
    out=a.quo([n//gcd for n in out],a.pw([-1,0,1],3))
    assert len(out)==119
    print('R resultant degree after removing r^28 and (r²-1)^3',len(out)-1)
    return out

def unitcheck():
    import signed_pure as sp
    V=universal()
    R=discr_resultant(V)
    p=37
    assert R[0]%p==29 and R[-1]%p==1
    roots=[]
    prev=sp.p
    sp.p=p
    for r in sorted({c**3%p for c in range(1,p)}):
        if sum(h*pow(r,i,p) for i,h in enumerate(R))%p:continue
        roots.append(r)
        f=sp.trim([sum(b[i]*r**j for j,b in enumerate(V) if i<len(b))%p for i in range(16)])
        assert len(f)==15 and len(sp.gcd(f,sp.dep(f)))==1
    assert roots==[11,26]
    sp.p=prev
    print('unit cube roots of remaining resultant mod 37',roots,'both R specializations squarefree of degree 14')
if __name__=='__main__':unitcheck()
