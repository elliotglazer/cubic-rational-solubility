"""Independent finite lattice checks for Appendices B and C.

Construct the 27 line pairing from the grid and the incidence rules. Recover
integral matrices for all 216 permutations of the three root triples. For every
possible rotation subgroup and compatible subgroup of the signs, compute the
dimensions of H^1(Pic)[2] and H^1(Pic)[3] by comparing fixed points modulo
2 or 3 with rational fixed points. These checks are not a proof of the Galois
interpretation or of the Brauer evaluations.
"""
from fractions import Fraction
from itertools import permutations, product

I=range(3)
T=list(product(I,repeat=3))
U=list(product(range(2),repeat=3))
A=list(permutations(I))
zero=(0,0,0)
ident=tuple(I)
grid=[("L",i,j) for i,j in product(I,repeat=2)]
graphs=[("N",a,k) for a in A for k in I]
lines=grid+graphs
B=("B",0,0)
basis=[B,("L",0,0),("L",0,1),("L",1,0),("L",1,1),
       ("N",ident,0),("N",ident,1)]

def pairing(a,b):
    if a==B or b==B:
        return 3 if a==b else 1
    if a==b:
        return -1
    if a[0]=="L":
        if b[0]=="L":
            return int(a[1]==b[1] or a[2]==b[2])
        return int(b[1][a[1]]==a[2])
    if b[0]=="L":
        return pairing(b,a)
    fixed=sum(i==j for i,j in zip(a[1],b[1]))
    return int((fixed==1 and a[2]==b[2]) or (fixed==0 and a[2]!=b[2]))

def transform(a,perm):
    d,h,j=perm
    if a==B:
        return a
    if a[0]=="L":
        return ("L",d[a[1]],h[a[2]])
    pi=tuple(h[a[1][d.index(i)]] for i in I)
    return ("N",pi,j[a[2]])

def dot(a,b):
    return sum(x*y for x,y in zip(a,b))

def matvec(m,x):
    return tuple(dot(row,x) for row in m)

def sub(x,y):
    return tuple(a-b for a,b in zip(x,y))

def transpose(m):
    return tuple(zip(*m))

n=len(basis)
identity=tuple(tuple(int(i==j) for j in range(n)) for i in range(n))
gram=tuple(tuple(pairing(i,j) for j in basis) for i in basis)

def inverse(m):
    rows=[[Fraction(x) for x in row+eye] for row,eye in zip(m,identity)]
    det=1
    for i in range(n):
        j=next(j for j in range(i,n) if rows[j][i])
        if j!=i:
            rows[i],rows[j]=rows[j],rows[i]
            det*=-1
        d=rows[i][i]
        det*=d
        rows[i]=[x/d for x in rows[i]]
        for j in range(n):
            if i!=j:
                rows[j]=[x-rows[j][i]*y for x,y in zip(rows[j],rows[i])]
    assert abs(det)==1
    assert all(x.denominator==1 for r in rows for x in r[n:])
    return tuple(tuple(map(int,r[n:])) for r in rows)

gi=inverse(gram)
coords={a:matvec(gi,tuple(pairing(a,x) for x in basis)) for a in lines+[B]}
assert all(dot(coords[x],matvec(gram,coords[y]))==pairing(x,y)
           for x in lines for y in lines)
assert all(sum(pairing(x,y)==1 for y in lines)==10 for x in lines)

def action(t,s):
    return tuple(tuple(((-1)**c*i+k)%3 for i in I) for k,c in zip(t,s))

actions={}
for t,s in product(T,U):
    a=action(t,s)
    m=transpose(tuple(coords[transform(x,a)] for x in basis))
    assert all(matvec(m,coords[x])==coords[transform(x,a)] for x in lines)
    actions[t,s]=m
print("27 line pairing, unimodular basis and",len(actions),"integral actions verified")

def rank(rows,p):
    pivots={}
    for row in rows:
        v=[x%p if p else Fraction(x) for x in row]
        for i in range(n):
            if not v[i]:
                continue
            if i in pivots:
                if p:
                    v=[(x-v[i]*y)%p for x,y in zip(v,pivots[i])]
                else:
                    v=[x-v[i]*y for x,y in zip(v,pivots[i])]
            else:
                if p:
                    pivots[i]=[(x*pow(v[i],-1,p))%p for x in v]
                else:
                    pivots[i]=[x/v[i] for x in v]
                break
        if len(pivots)==n:
            break
    return len(pivots)

def subspaces(allvectors,p):
    known={frozenset([zero]):[]}
    for x in allvectors:
        for space,gens in list(known.items()):
            if x in space:
                continue
            new=frozenset(tuple((u+i*v)%p for u,v in zip(y,x))
                          for y in space for i in range(p))
            if new not in known:
                known[new]=gens+[x]
    return known

def agree(space,i,j):
    return any(all((x[i]-a*x[j])%3==0 for x in space) for a in (1,2))

def preserves(R,s):
    return all(tuple(((-1)**u*x)%3 for u,x in zip(s,r)) in R for r in R)

rotations=subspaces(T,3)
signs=subspaces(U,2)
assert len(rotations)==28 and len(signs)==16
counts={}
for R,gens in rotations.items():
    if not all(any(r[i] for r in R) for i in (0,2)):
        continue
    hirr=any(r[1] for r in R)
    for S,sgens in signs.items():
        if not all(preserves(R,s) for s in sgens):
            continue
        delta_h=all(s[0]==s[1] for s in S)
        hsplit=all(not s[1] for s in S)
        P=[actions[t,zero] for t in gens]+[actions[zero,s] for s in sgens]
        rows=[sub(r,z) for m in P for r,z in zip(m,identity)]
        rational=rank(rows,0)
        h2=rational-rank(rows,2)
        h3=rational-rank(rows,3)
        if hirr:
            expected=int(delta_h and not agree(R,0,1))
        else:
            expected=int(delta_h)+int(hsplit and agree(R,0,2))
        assert h2==0 and h3==expected,(R,S,h2,h3,expected)
        key=("irreducible H" if hirr else "reducible H",h3)
        counts[key]=counts.get(key,0)+1
print("Sign and rotation groups by H case and three-rank",sorted(counts.items()))

# Verify both divisor differences and the mixed relation in Appendix B.
a=[0,-1,1]
l=lambda i,j: ("L",i,j)
ell=lambda data:sum(i*j*data[i,j] for i,j in product(I,repeat=2))%3
assert ell({(i,j):a[i]*a[j] for i,j in product(I,repeat=2)})==1
for i,j in product(I,repeat=2):
    assert pairing(l(2,2),l(i,j))-pairing(l(2,1),l(i,j))==(a[i-1]-a[i])*a[j]
    assert pairing(l(2,2),l(i,j))-pairing(l(1,2),l(i,j))==a[i]*(a[j-1]-a[j])
    assert ell({(r,s):pairing(l(i,j),l(r,s)) for r,s in product(I,repeat=2)})==0
    d1=lambda i,j:int(i==2)*(int(j==2)-int(j==1))
    d2=lambda i,j:int(j==2)*(int(i==2)-int(i==1))
    assert d1(i,(j-1)%3)-d1(i,j)-d2((i-1)%3,j)+d2(i,j)==int(i==2)-int(j==2)
print("Generator, mixed divisor relation and classification checks passed")
