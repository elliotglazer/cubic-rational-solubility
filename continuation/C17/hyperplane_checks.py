"""Finite algebra checks for hyperplanes.tex and lattice.tex."""
from itertools import product

def basis(i):
    return tuple(int(i==j) for j in range(7))


def add(x,y): return tuple(a+b for a,b in zip(x,y))
def mul(c,x): return tuple(c*a for a in x)
def sub(x,y): return add(x,mul(-1,y))
def dot(x,y): return x[0]*y[0]-sum(a*b for a,b in zip(x[1:],y[1:]))
def root(i,j,k): return sub(basis(0),add(add(basis(i),basis(j)),basis(k)))
def diff(i,j): return sub(basis(i),basis(j))
def refl(a,x): return add(x,mul(dot(a,x),a))
def act(a,b,x): return refl(a,refl(b,x))
def matrix(f):return tuple(f(basis(i)) for i in range(7))


pairs=[(diff(1,2),diff(2,3)),(diff(4,5),diff(5,6)),
       (root(1,2,3),root(4,5,6))]
for i,(a,b) in enumerate(pairs):
    assert dot(a,a)==dot(b,b)==-2 and dot(a,b)==1
    for c,d in pairs[:i]:
        assert dot(a,c)==dot(a,d)==dot(b,c)==dot(b,d)==0
    assert matrix(lambda x:act(a,b,act(a,b,act(a,b,x))))==matrix(lambda x:x)
    assert matrix(lambda x:act(a,b,x))!=matrix(lambda x:x)
    assert matrix(lambda x:refl(a,act(a,b,refl(a,x))))==matrix(lambda x:act(b,a,x))
def rotation(z,x):
    for k,(a,b) in zip(z,pairs):
        for _ in range(k):
            x=act(a,b,x)
    return x
assert len({matrix(lambda x:rotation(z,x)) for z in product(range(3),repeat=3)})==27
a,b=pairs[-1]
assert tuple(refl(root(1,5,6),refl(root(1,2,4),x)) for x in (a,b))==(diff(4,3),diff(1,4))
assert tuple(refl(root(1,2,5),x) for x in (a,diff(3,4)))==(diff(5,3),diff(3,4))
print('three orthogonal A2 pairs, 27 rotations, and two conjugacies verified')

n=0
for q in [5,7,11,13,17,19,23,29,31,37,41]:
    for i in range(1,q):
        for j in range(q):
            # Short Weierstrass coefficients at the cusp.
            a=q*i
            b=q*q*j
            disc=-16*(4*a**3+27*b*b)
            assert disc%q**3==0 and disc%q**4!=0
            assert (a*a)%q**2==0 and (a*a)%q**3!=0
            # At a nodal cubic with node (1,0).
            a=-3+q*j
            b=2+q*(i-j)
            disc=-16*(4*a**3+27*b*b)
            assert disc%q==0 and disc%q**2!=0
            n+=1
print('cusp and nodal deformation valuation pairs',n)

# Two elementary groups modulo 3 and 9.
for modulus in [3,9]:
    seen={(1,0,0,1)}
    todo=list(seen)
    while todo:
        a,b,c,d=todo.pop()
        for x in ((a,(a+b)%modulus,c,(c+d)%modulus),
                  ((a+b)%modulus,b,(c+d)%modulus,d)):
            if x not in seen:
                todo.append(x)
                seen.add(x)
    assert len(seen)==modulus**3*(3**2-1)//3**2
    print('SL2 elementary generation modulo',modulus,'order',len(seen))

from itertools import permutations
def determinant(a):
    size=len(a)
    if size==1: return a[0][0]
    return sum((-1)**j*a[0][j]*determinant(
        [row[:j]+row[j+1:] for row in a[1:]]) for j in range(size))
simple=[diff(i,i+1) for i in range(1,6)]+[root(1,2,3)]
cartan=[[-dot(x,y) for y in simple] for x in simple]
assert determinant(cartan)==3
seen={0}
for _ in range(6):
    seen|={i for i in range(6) for j in seen if not cartan[i][j]}
assert len(seen)==6
print("E6 Cartan determinant and connectivity of commuting graph", determinant(cartan),len(seen))

def compose(A,B):
    def apply(x):
        return tuple(sum(y*r[j] for y,r in zip(x,A)) for j in range(7))
    return tuple(apply(x) for x in B)

generators=[matrix(lambda x:act(sub(sub(sub(basis(0),basis(i)),basis(j)),basis(k)),diff(l,m),x))
            for i,j,k,l,m in [tuple(sorted(set(range(1,6))-{l,m}))+(l,m)
            for l in range(1,6) for m in range(l+1,6)]]
identity=matrix(lambda x:x)
D={identity}
for R in generators:
    assert compose(R,R)==identity
    assert all(compose(R,Q)==compose(Q,R) for Q in generators)
    D|={compose(R,Q) for Q in D}
assert len(D)==16
chars={frozenset(i for i in range(5) if m>>i&1) for m in range(1,32) if bin(m).count("1")<=2}
orbits=set()
for x in chars:
    orbits.add(frozenset(frozenset(s[i] for i in x) for s in permutations(range(5))))
assert sorted(map(len,orbits))==[5,10]
print('D5 sign group, nontrivial character orbit sizes',len(D),sorted(map(len,orbits)))

# Marked cubic with fixed plane section, 6 variables (d,p_1,...,p_5).
def unit(i):
    return tuple(int(i==j) for j in range(6))
p=[unit(i) for i in range(1,6)]+[(3,-1,-1,-1,-1,-1)]
M=[sub(p[i],p[i+1]) for i in range(5)]+[(1,-1,-1,-1,0,0)]
assert abs(determinant([list(row) for row in M]))==3
def combine(M,a):
    return tuple(sum(row[j]*x for row,x in zip(M,a)) for j in range(len(M[0])))
kernel=[a for a in product(range(3),repeat=6) if all(n%3==0 for n in combine(M,a))]
assert len(kernel)==3
geo=[diff(i,i+1) for i in range(1,6)]+[root(1,2,3)]
r=(-3,4,1,1,1,1,1)
assert all(any(all((x-k*y)%3==0 for x,y in zip(combine(geo,a),r)) for k in range(3)) for a in kernel)
assert any(all((x-y)%3==0 for x,y in zip(combine(geo,a),r)) for a in kernel)
print('fixed plane determinant and modulo-three kernel',abs(determinant([list(row) for row in M])),kernel)

# Small point counts via the nonsquare t with t^2=2 over F5.
def multiply5(x,y):
    a,b=x;c,d=y
    return ((a*c+2*b*d)%5,(a*d+b*c)%5)
def add5(x,y):return ((x[0]+y[0])%5,(x[1]+y[1])%5)
for q in (5,25):
    els=list(product(range(5),range(q//5)))
    def rhs(x):
        return add5(add5(multiply5(multiply5(x,x),x),x),(2,0))
    n=1+sum(multiply5(y,y)==rhs(x) for x,y in product(els,repeat=2))
    assert n==(4 if q==5 else 32)
    print('E1 count',q,n)

# Concrete C1 tritangent class.  At three X is a unit, so scale to X=1;
# solve the norm equation for A,b at each precision.
for m in (3,4,5,6):
    q=3**m
    roots=[z for z in range(q*3) if (z*z+23)%(q*3)==0]
    assert len(roots)==2
    hits=[0,0]
    for a,b in product(range(q),repeat=2):
        if (4*a*(a*a-b*b)-1+9*a*a-4*b**3)%q: continue
        for z in roots:
            numerator=((2-z)*(1+2*b)+9*a)%(q*3)
            if not numerator:continue
            v=-1
            while numerator%3==0:
                v+=1
                numerator//=3
            j=int(z%3==2)
            assert v%3==(1 if j else 2), (m,a,b,z,v)
            hits[j]+=1
    print("C1 order readings at 3 mod",q,hits)
for a,b in product(range(-10,11),repeat=2):
    # Work modulo a polynomial that splits over Q(sqrt(-23)).
    # Evaluation in a split prime of large characteristic also checks signs.
    for q in (13,29,31,41,47,59,71,73,101):
        for z in range(q):
            if (z*z+23)%q:continue
            t=(2+z)*pow(3,-1,q)%q
            x=-2*b-t*a
            f=4*a*(a*a-b*b)-x**3+9*a*a*x-4*b**3
            assert (f-4*((b+t*a)**3-a*(b+t*a)**2+a**3))%q==0
print("C1 plane and norm signs checked")
