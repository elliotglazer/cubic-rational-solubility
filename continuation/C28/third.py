"""Exact polynomial resultant calculation, coefficients Z[zeta], zeta^2+zeta+1=0."""
def clean(P):
    return {m:c for m,c in P.items() if c!=(0,0)}
def add(*Ps):
    out={}
    for P in Ps:
        for m,(u,v) in P.items():
            a,b=out.get(m,(0,0))
            out[m]=a+u,b+v
    return clean(out)
def prod(*Ps):
    out=one
    for P in Ps:
        q={}
        for (m,n,k),(a,b) in out.items():
            for (l,r,s),(u,v) in P.items():
                key=(m+l,n+r,k+s)
                d,e=q.get(key,(0,0))
                q[key]=d+a*u-b*v,e+a*v+b*u-b*v
        out=clean(q)
    return out
def neg(P):
    return {m:(-u,-v) for m,(u,v) in P.items()}
def minus(P,Q):
    return add(P,neg(Q))
def power(P,n):
    return prod(*([P]*n))
def zsplit(P):
    assert all(k%3==0 and k<=9 for i,j,k in P)
    return [{(i,j,0):v for (i,j,k),v in P.items() if k==3*h} for h in range(4)]
def res(P,Q):
    p,q=zsplit(P)[::-1],zsplit(Q)[::-1]
    M=[[{}]*i + L +[{}]*(2-i) for L in (p,q) for i in range(3)]
    mp={0:one}
    for row in M:
        nxt={}
        for idx in range(6):
            bit=1<<idx
            if not row[idx]:continue
            for used,K in mp.items():
                if used&bit:continue
                v=prod(row[idx],K)
                if bin(used>>idx).count('1')%2:v=neg(v)
                nxt[used|bit]=add(nxt.get(used|bit,{}),v)
        mp=nxt
    return mp[63]
def divide(P,Q):
    n=max(Q);d,e=Q[n];norm=d*d-d*e+e*e
    R={}
    while P:
        m=max(P)
        k=tuple(i-j for i,j in zip(m,n))
        if min(k)<0:return None
        a,b=P[m]
        u,v=a*(d-e)+b*e,d*b-a*e
        if u%norm or v%norm:return None
        t={k:(u//norm,v//norm)}
        R.update(t)
        P=minus(P,prod(t,Q))
    return R
def factor(P,fac):
    assert P
    parts=[]
    for label,Q in fac:
        n=0
        while True:
            T=divide(P,Q)
            if T is None:break
            P=T;n+=1
        if n:parts.append((label,n))
    return parts,P
one={(0,0,0):(1,0)}
R={(1,0,0):(1,0)}
S={(0,1,0):(1,0)}
z={(0,0,1):(1,0)}
w={(0,0,0):(0,1)}
W=[one,w,power(w,2)]
P=[prod(minus(z,prod(b,R)),minus(z,prod(b,S))) for b in W]
D=[minus(z,b) for b in W]
den=prod(*P,*D)
def numerator(sign):
    v=neg(prod({(0,0,0):(3,0)},W[sign],den))
    for i in range(3):
        j=(i+sign)%3
        k=(i-sign)%3
        v=add(v,prod(P[i],P[i],D[j],D[j],P[k],D[k]))
    return v
N=numerator(1)
Nb=numerator(-1)
fac=[('R',R),('S',S),('R+S',add(R,S))]
for i,b in enumerate(W):
    fac.append(('R-w^'+str(i),minus(R,b)))
    fac.append(('S-w^'+str(i),minus(S,b)))
    fac.append(('R-w^'+str(i)+'S',minus(R,prod(b,S))))
if __name__=='__main__':
    print('coefficients of the first polynomial',zsplit(N))
    print('coefficients of the second polynomial',zsplit(Nb))
    for label,Q in [('Den',den),('Nbar',Nb)]:
        v=res(N,Q)
        parts,E=factor(v,fac)
        print(label,len(v),parts,len(E),E if len(E)<50 else list(E.items())[:15])
    # Distinct roots of generic N, by one specialization modulo 13.
    # zeta->3, R->2, S->4. Search another pair if necessary.
    for r in range(1,13):
        for t in range(1,13):
            if len({1,r**3%13,t**3%13})<3:continue
            def ev(p):
                return sum((u+3*v)*r**a*t**b for (a,b,k),(u,v) in p.items())%13
            d,c,b,a=map(ev,zsplit(N))
            disc=(18*a*b*c*d-4*b**3*d+b*b*c*c-4*a*c**3-27*a*a*d*d)%13
            if disc and (r+t)%13:
                print('squarefree specialization mod 13: R,S,ζ, coefficients low to high, discriminant',r,t,3,(d,c,b,a),disc)
                raise SystemExit
    raise AssertionError
