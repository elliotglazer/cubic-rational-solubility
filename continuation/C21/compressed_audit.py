"""Independent bar-resolution audit of C30/compressed.md, pure commutators and parity.
No imported code or packages. Matrix rows represent linear forms, over F_3 except
for the last arithmetic test.
"""
from itertools import product,combinations,combinations_with_replacement
from collections import Counter

def rank(rows):
    pivots={}
    for row in rows:
        r={k:v%3 for k,v in row.items() if v%3}
        while r:
            j=min(r)
            if j not in pivots:
                pivots[j]={i:(r[j]*v)%3 for i,v in r.items()};break
            coef=r[j]
            for i,v in pivots[j].items():
                c=(r.get(i,0)-v*coef)%3
                if c:r[i]=c
                elif i in r:del r[i]
    return len(pivots)
def mt(m):return list(zip(*m))
def mm(m,n):return [[sum(x*y for x,y in zip(a,b))%3 for b in mt(n)]for a in m]
def linear(row,x):return sum(a*b for a,b in zip(row,x))%3
def act(m,x):return tuple(linear(row,x) for row in m)
G=list(product((1,-1),(1,-1),range(3),range(3)))
def mul(g,h):
    i,j,u,a=g;k,l,v,b=h
    return i*k,j*l,(u+i*v)%3,(a+i*j*b)%3
def inv(g):
    i,j,u,a=g
    return i,j,(-i*u)%3,(-i*j*a)%3
# Coordinates d, a, b, c, z. Rotation u U+a A followed on the right
# by the sign complement. E-coordinates of eta are -u,-a,0.
def V(g):
    i,j,u,a=g
    return [[1,0,0,0,0],[-u,i,0,0,0],[-a,0,i*j,0,0],
         [0,0,0,i*j,0],[(-u*a)%3,a*i,u*i*j,-u*i*j,j]]
def mod3(m):return [[v%3 for v in row]for row in m]
assert all(mm(V(g),V(h))==mod3(V(mul(g,h))) for g,h in product(G,repeat=2))
def dual(g,start):
    return [row[start:] for row in mt(V(inv(g)))[start:]]
def sq(g,start,sym=False):
    z=dual(g,start);n=len(z)
    pairs=list((combinations_with_replacement if sym else combinations)(range(n),2))
    # Direct substitution in a bilinear form F -> z F z^tr.
    return [[(1 if sym else g[0])*(z[i][a]*z[j][b]+
             (z[i][b]*z[j][a] if sym else -z[i][b]*z[j][a])*(a!=b))
             for a,b in pairs] for i,j in pairs]
def invariants(R):
    n=len(R[G[0]])
    return n-rank({j:v-(i==j) for j,v in enumerate(row)}
                  for g in G for i,row in enumerate(R[g]))
def h1(R):
    n=len(R[G[0]])
    def rows():
        for g,h in product(G,repeat=2):
            for i,row in enumerate(R[g]):
                r=Counter({(g,i):1})
                r[(mul(g,h),i)]-=1
                for j,v in enumerate(row):r[(h,j)]+=v
                yield r
    return n*(len(G)-1)-rank(rows())+invariants(R)
def cyclic_strict(R):
    # Require f(g)=(g-1)t_g at every g, adding independent t_g variables.
    n=len(R[G[0]])
    def rows():
        for g,h in product(G,repeat=2):
            for i,row in enumerate(R[g]):
                r=Counter({(g,i):1})
                r[(mul(g,h),i)]-=1
                for j,v in enumerate(row):r[(h,j)]+=v
                yield r
        for g in G:
            for i,row in enumerate(R[g]):
                yield {(g,i):1,**{((2,g),j):(i==j)-v for j,v in enumerate(row)}}
    dim_fr=sum(invariants({f:R[g] for f in G}) for g in G)
    return n*(2*len(G)-1)-rank(rows())-dim_fr+invariants(R)
for title,f,wanted in [('V*',lambda g:dual(g,0),(1,3)),
                         ('Sym^2 M*',lambda g:sq(g,1,True),(4,0)),
                         ('Alt^2 M* chi',lambda g:sq(g,1),(0,None)),
                         ('Alt^2 V* chi',lambda g:sq(g,0),(1,None))]:
    R={g:f(g) for g in G}
    for g,h in product(G,repeat=2):assert mm(R[g],R[h])==mod3(R[mul(g,h)])
    assert invariants(R)==wanted[0]
    if wanted[1]!=None:assert h1(R)==wanted[1]
    print(title,'h0 =',invariants(R),'h1 =',h1(R))
    if title=='V*':
        assert cyclic_strict(R)==0
        print('strict H1 = 0')
stabs=Counter(sum(act(V(g),x)==x for g in G)
              for x in product((1,),range(3),range(3),range(3),range(3)))
print('Stabilisers',sorted(stabs.items()))
assert all(k%3 for k in stabs)
# A cyclotomic multiplier is necessary in the pure commutator.
# Z3[zeta] in basis 1,s, s^2+s+1=0. Let g multiply by a unit u.
def times(x,y):
    a,b=x;c,d=y
    return a*c-b*d,a*d+b*c-b*d
def minus(x,y):return tuple(a-b for a,b in zip(x,y))
def alt(x,y):return x[0]*y[1]-x[1]*y[0]
s=(0,1)
count=changed=trivial_action=trivial_changed=0
for x,u in product(product(range(9),repeat=2),repeat=2):
    k=alt(u,times(s,u))
    if not k%3:continue
    sx,gx=times(s,x),times(u,x);sgx=times(s,gx)
    raw=alt(minus(x,sx),minus(sx,sgx))-alt(minus(x,gx),minus(gx,sgx))
    normalized=raw-(1-k)*alt(x,sx)
    assert normalized==k*alt(x,sx)-alt(gx,sgx)==0
    count+=1
    changed+=int(raw%9!=0)
    if sum(u)%3==1:
        trivial_action+=1
        trivial_changed+=int(raw%9!=0)
assert changed
print('Mod-9 commuting scalar tests',count,'nonzero raw coboundaries',changed)
print('Tests reducing to identity',trivial_action,'nonzero raw coboundaries',trivial_changed)
# For this group Delta=chi*delta. At 2 the action on all 6 residual
# factors of U is fully diagonal. The possible inertia images contain
# either zero or one nontrivial character, since chi is unramified.
for delta in (1,-1):
    invol=(1,delta,0,0)
    e=V(invol)
    eig=[e[i][i] for i in range(1,5)]+[delta]*2
    dim=eig.count(1)
    assert dim==(6 if delta==1 else 1)
    print('Dyadic delta on inertia',delta,'invariant dim',dim)
