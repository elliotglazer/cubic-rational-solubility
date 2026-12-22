"""Generator tests for the saturated-row lemma on a nonsplit module.
These finite linear systems model readings, not arithmetic realizations.
D=O^2, T=D^2. Free generators are scalar deltas and two elements
acting by I+E12 and I respectively. Enumerate all numerator vectors of
torsion-plus-coboundaries and every row (x,y) in O/lambda^q.
"""
from itertools import product

def ring(q):
    return list(product(range(3**((q+1)//2)),range(3**(q//2))))

def test(q):
    n,m=3**((q+1)//2),3**(q//2)
    half=pow(2,-1,n)
    def add(a,b):
        return ((a[0]+b[0])%n,(a[1]+b[1])%m)
    def mul(a,b):
        return ((a[0]*b[0]-3*a[1]*b[1])%n,
                (a[0]*b[1]+a[1]*b[0])%m)
    zero=(0,0)
    # d(v) of v=(w1/lambda,w2/lambda).  The second numerator is
    # lambda times z, since the residual torsion must be fixed by I+E12.
    # On each delta, d(v)=((sigma-1)/lambda)w, a unit times w.
    unit=(-half,half)
    lam=(0,1)
    R=ring(q)
    B=set()
    for w1 in ring(q+1):
        for z in R:
            w2=(-3*z[1],z[0])
            d0=(mul(unit,w1),mul(unit,w2))
            if d0==(zero,zero):
                B.add((z,zero,zero))
    assert len(B)==3
    # At the remaining four deltas, X reads lambda times a basis vector.
    # Hence one separately tests lambda x, lambda y in both coordinates.
    sizes=[]
    for u in range(3):
        kernel=set()
        for x,y in product(R,repeat=2):
            if mul(lam,x)!=zero or mul(lam,y)!=zero:
                continue
            if (add(x,y),x if u>=1 else zero,y if u==2 else zero) in B:
                kernel.add((x,y))
        top=(-3)**((q-1)//2)
        digit=(top,0) if q%2 else (0,top)
        expected={(mul(digit,(x,0)),mul(digit,(y,0)))
                  for x,y in product(range(3),repeat=2)
                  if (not u or not x) and (u!=2 or not y)}
        assert kernel==expected
        sizes.append(len(kernel))
    print('two rows, q',q,'counts for residual ranks 0,1,2',sizes)

for q in range(1,6):
    test(q)
