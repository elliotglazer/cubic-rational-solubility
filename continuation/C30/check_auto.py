from itertools import permutations, product
from collections import Counter
X=range(4)
pairings=sorted({frozenset({frozenset(p[:2]),frozenset(p[2:])}) for p in permutations(X)}, key=lambda S:sorted(tuple(sorted(t)) for t in S))
def mul(g,h):return tuple(g[i] for i in h)
def inv(g):return tuple(g.index(i) for i in range(len(g)))
def q(g):return tuple(pairings.index(frozenset(frozenset(g[i] for i in t) for t in S)) for S in pairings)
S4=list(permutations(X));id4=tuple(X)
n=0
for x in X:
 s={q(g):g for g in S4 if g[x]==x}
 assert len(s)==6
 def c(g):return mul(s[q(g)],inv(g))
 for g,h in product(S4,repeat=2):
  assert c(mul(g,h))==mul(c(g),mul(g,mul(c(h),inv(g))))
  assert q(c(g))==(0,1,2)
  assert (c(g)==id4)==(g[x]==x)
  n+=1
print(n,'S4 section and cocycle checks')
# Every three-subgroup in AGL_2(3) is conjugate into the upper unipotent subgroup.
P=tuple(product(range(3),repeat=3))
def times(g,h):
 k,x,y=g;l,z,w=h
 return (k+l)%3,(x+z+k*w)%3,(y+w)%3
def generated(B):
 H=set([(0,0,0)])
 while True:
  K=H|{times(g,h) for g in H for h in B}
  if H==K:return frozenset(H)
  H=K
groups={generated([])}
for _ in range(3):groups|={generated(tuple(H)+(g,)) for H in groups for g in P}
pts=list(product(range(3),repeat=2))
lines={frozenset((a,b) for a,b in pts if (a*x+b*y-z)%3==0) for x,y,z in P if (x,y)!=(0,0)}
def act(g,p):
 k,x,y=g;a,b=p
 return (a+k*b+x)%3,(b+y)%3
count=Counter()
for H in groups:
 fixed=any(all(act(g,p)==p for g in H) for p in pts)
 stable=[L for L in lines if all(act(g,p) in L for g in H for p in L)]
 if not fixed and stable:
  assert len([g for g in H if g[0]==0])==3
  assert len(stable)==3 and all(not(L&M) for L in stable for M in stable if L!=M)
 count[(len(H),fixed,len(stable))]+=1
print('affine Sylow subgroup patterns',sorted(count.items()))
# Tangent substitution x=ut-u² y. In this exact ring u³=1.
exec(open('phi_identity.py').read().split('A_inv=')[0])
t=s;y=q;x=u*t-u**2*y
S0=x**3+y**3+3*t*x*y+A*x+B*y-(t**3+u*t*A+(B-u**2*A)*y)
assert not sum((v*A**a*B**b*q**i*u**(j%3)*t**k for (a,b,i,j,k),v in S0.d.items()),Laurent(0)).d
print('trihedral tangent identity holds')
