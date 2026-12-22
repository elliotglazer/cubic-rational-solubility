"""Finite F_3 tests for C12/rank.md, independent of the prime-value hypotheses."""
from itertools import product

def spanbasis(rows):
    pivots = {}
    for row in rows:
        y=list(row)
        for c,v in sorted(pivots.items()):
            k=y[c]
            if k:
                y=[(x-k*z)%3 for x,z in zip(y,v)]
        if any(y):
            i=next(i for i,t in enumerate(y) if t)
            v=tuple(t*y[i]%3 for t in y)
            for c,h in tuple(pivots.items()):
                pivots[c]=tuple((x-h[i]*z)%3 for x,z in zip(h,v))
            pivots[i]=v
    return tuple(v for c,v in sorted(pivots.items()))

def lin(a,x,b,y):
    return tuple((a*t+b*s)%3 for t,s in zip(x,y))

def vectors(n):
    return product(range(3),repeat=n)

def space(base,n):
    return tuple(tuple(sum(c*v[i] for c,v in zip(coeffs,base))%3 for i in range(n))
                      for coeffs in vectors(len(base)))

def spaces(n):
    ss={()}
    for i in range(n):
        ss.update(spanbasis(l+(v,)) for l in tuple(ss) if len(l)==i for v in vectors(n))
    return ss

def mv(B,x):
    return tuple(sum(t*z for t,z in zip(r,x))%3 for r in B)

def Bmat(b,p,g,U,V,G):
    return ((0,b,-g),(-b,U,G),(-g,-G,V))

def signed_tests(delta):
    # Signs on (b, psi, gamma, U, V, G)
    signs=(1,1,delta,-1,-1,-delta)
    pl=[i for i,d in enumerate(signs) if d==1]
    mi=[i for i,d in enumerate(signs) if d==-1]
    def embed(v,ind):
        return tuple(v[ind.index(i)] if i in ind else 0 for i in range(6))
    nfull=nker=nproper=nq=0
    msign=(-1,1,delta)
    mspaces=[set(space(b,3)) for b in spaces(3) if len(b) in (1,2)]
    proper=[v for v in mspaces if all(tuple(c*d%3 for c,d in zip(x,msign)) in v for x in v)]
    assert len(proper)==10
    for bp,bm in product(spaces(len(pl)),spaces(len(mi))):
        base=tuple(embed(v,pl) for v in bp)+tuple(embed(v,mi) for v in bm)
        if len(spanbasis(tuple(x[:3] for x in base)))!=3:
            continue
        nfull+=1
        allv=space(base,6)
        ker=[Bmat(*x) for x in allv if x[:3]==(0,0,0)]
        if any(all(mv(B,y)==(0,0,0) for B in ker) for y in vectors(3) if y[1:]!=(0,0)):
            continue
        nker+=1
        probes=[Bmat(*x) for x in allv if sum(t!=0 for t in x[:3])<=1]
        for sub in proper:
            assert any(mv(B,y) not in sub for y in sub for B in probes)
            nproper+=1
        pairs=[(i,j) for i in range(3) for j in range(3) if msign[i]==-1 and msign[j]==1]
        assert len(pairs)==2
        def q(a,x,B):
            y=mv(B,x)
            return sum(t*(x[i]*y[j]-x[j]*y[i]) for t,(i,j) in zip(a,pairs))%3
        for a in vectors(2):
            if any(a):
                assert any(q(a,x,B) for B in probes for x in vectors(3))
                nq+=1
    print("sign",delta,"full",nfull,"(158)",nker,"proper span checks",nproper,"quadratic checks",nq)

def matrix_tests():
    count=0
    for m in (1,2,3):
        for x0,x1,x2 in product(vectors(m),repeat=3):
            dx=len(spanbasis((x0,x1)))
            dy=len(spanbasis((x2,)))
            rows=[]
            for v in (x0,x1):
                for i in range(m):
                    rows.append(tuple(v[c] if i==r else 0 for r in range(m) for c in range(m)))
            for i in range(m):
                rows.append(tuple(x2[r] if i==c else 0 for r in range(m) for c in range(m)))
            assert len(spanbasis(rows))==m*(dx+dy)-dx*dy
            count+=2 # reversing sign groups amounts to replacing C by its transpose
    print("two signed shared-matrix rank checks",count)

def tangent_tests():
    count=0
    for p in (7,13,19):
        # Work in split components; vary nonzero C,C' with all three roots split.
        cubes={a**3%p for a in range(1,p)}
        for C,Cp in product(cubes,repeat=2):
            for x,xp in product(range(1,p),repeat=2):
                if x**3%p in (C*C%p,-C*C%p) or xp**3%p in (Cp*Cp%p,-Cp*Cp%p):
                    continue
                A=(x**3*pow(C,-1,p)-C)%p
                Ap=(xp**3*pow(Cp,-1,p)-Cp)%p
                O=(x,1,xp,1)
                diag=(pow(C*A,-1,p),-C*pow(A,-1,p),-pow(Cp*Ap,-1,p),Cp*pow(Ap,-1,p))
                def cub(y):
                    return sum(a*t**3 for a,t in zip(diag,y))%p
                L=tuple(a*t*t%p for a,t in zip(diag,O))
                assert not cub(O)
                roots=[i for i in range(1,p) if (i**3-C**2)%p==0]
                rootsp=[i for i in range(1,p) if (i**3-Cp**2)%p==0]
                boundary=set()
                for a,b in product(roots,rootsp):
                    l=(L[0]*a+L[1])%p
                    r=(L[2]*b+L[3])%p
                    assert l*r%p
                    y=(a*r%p,r,-b*l%p,-l%p)
                    assert not cub(y) and sum(h*t for h,t in zip(L,y))%p==0
                    boundary.add(tuple(t*pow(r,-1,p)%p for t in y))
                assert len(boundary)==9
                # Reduce tangent quadratic modulo O by setting z'=0.
                def qt(s,t):
                    w=-(L[1]*s+L[2]*t)*pow(L[0],-1,p)%p
                    return sum(a*q*r*r for a,q,r in zip(diag,O,(w,s,t,0)))%p
                nzero=sum(qt(1,t)==0 for t in range(p))+(qt(0,1)==0)
                assert nzero==1+(1 if pow(x*xp,(p-1)//2,p)==1 else -1)
                count+=1
    print("geometric tangent and node discriminant checks",count)

if __name__=='__main__':
    signed_tests(1)
    signed_tests(-1)
    matrix_tests()
    tangent_tests()
